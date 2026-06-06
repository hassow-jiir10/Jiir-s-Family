from fastapi import FastAPI, APIRouter
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict
from typing import List
import uuid
from datetime import datetime, timezone


ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app without a prefix
app = FastAPI()

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")


# Define Models
class StatusCheck(BaseModel):
    model_config = ConfigDict(extra="ignore")  # Ignore MongoDB's _id field
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    client_name: str
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class StatusCheckCreate(BaseModel):
    client_name: str

# Add your routes to the router instead of directly to app
@api_router.get("/")
async def root():
    return {"message": "Hello World"}

@api_router.post("/status", response_model=StatusCheck)
async def create_status_check(input: StatusCheckCreate):
    status_dict = input.model_dump()
    status_obj = StatusCheck(**status_dict)
    
    # Convert to dict and serialize datetime to ISO string for MongoDB
    doc = status_obj.model_dump()
    doc['timestamp'] = doc['timestamp'].isoformat()
    
    _ = await db.status_checks.insert_one(doc)
    return status_obj

@api_router.get("/status", response_model=List[StatusCheck])
async def get_status_checks():
    # Exclude MongoDB's _id field from the query results
    status_checks = await db.status_checks.find({}, {"_id": 0}).to_list(1000)
    
    # Convert ISO string timestamps back to datetime objects
    for check in status_checks:
        if isinstance(check['timestamp'], str):
            check['timestamp'] = datetime.fromisoformat(check['timestamp'])
    
    return status_checks


# Import models and routes
from models import ContactSubmission, ContactSubmissionCreate, QuoteRequest, QuoteRequestCreate

# Contact form endpoints
@api_router.post("/contact", response_model=dict)
async def submit_contact_form(contact_data: ContactSubmissionCreate):
    """Submit a contact form"""
    try:
        # Create contact submission object
        contact_submission = ContactSubmission(**contact_data.model_dump())
        
        # Convert to dict and serialize datetime
        doc = contact_submission.model_dump()
        doc['created_at'] = doc['created_at'].isoformat()
        
        # Insert into database
        result = await db.contact_submissions.insert_one(doc)
        
        if result.inserted_id:
            logger.info(f"Contact form submitted by {contact_data.email}")
            return {
                "success": True,
                "message": "Thank you for contacting us! We will get back to you soon.",
                "data": {"id": contact_submission.id}
            }
        else:
            return {
                "success": False,
                "message": "Failed to submit contact form"
            }
    except Exception as e:
        logger.error(f"Error submitting contact form: {str(e)}")
        return {
            "success": False,
            "message": "An error occurred while processing your request"
        }


@api_router.get("/contact", response_model=dict)
async def get_contact_submissions():
    """Get all contact submissions"""
    try:
        submissions = await db.contact_submissions.find({}, {"_id": 0}).sort("created_at", -1).to_list(1000)
        
        # Convert ISO string timestamps back to datetime objects
        for submission in submissions:
            if isinstance(submission.get('created_at'), str):
                submission['created_at'] = datetime.fromisoformat(submission['created_at'])
        
        return {
            "success": True,
            "data": submissions
        }
    except Exception as e:
        logger.error(f"Error fetching contact submissions: {str(e)}")
        return {
            "success": False,
            "message": "An error occurred while fetching submissions"
        }


# Quote request endpoints
@api_router.post("/quote", response_model=dict)
async def submit_quote_request(quote_data: QuoteRequestCreate):
    """Submit a quote request"""
    try:
        # Create quote request object
        quote_request = QuoteRequest(**quote_data.model_dump())
        
        # Convert to dict and serialize datetime
        doc = quote_request.model_dump()
        doc['created_at'] = doc['created_at'].isoformat()
        
        # Insert into database
        result = await db.quote_requests.insert_one(doc)
        
        if result.inserted_id:
            logger.info(f"Quote request submitted by {quote_data.email}")
            return {
                "success": True,
                "message": "Quote request received! Our team will contact you within 24 hours.",
                "data": {"id": quote_request.id}
            }
        else:
            return {
                "success": False,
                "message": "Failed to submit quote request"
            }
    except Exception as e:
        logger.error(f"Error submitting quote request: {str(e)}")
        return {
            "success": False,
            "message": "An error occurred while processing your request"
        }


@api_router.get("/quote", response_model=dict)
async def get_quote_requests():
    """Get all quote requests"""
    try:
        quotes = await db.quote_requests.find({}, {"_id": 0}).sort("created_at", -1).to_list(1000)
        
        # Convert ISO string timestamps back to datetime objects
        for quote in quotes:
            if isinstance(quote.get('created_at'), str):
                quote['created_at'] = datetime.fromisoformat(quote['created_at'])
        
        return {
            "success": True,
            "data": quotes
        }
    except Exception as e:
        logger.error(f"Error fetching quote requests: {str(e)}")
        return {
            "success": False,
            "message": "An error occurred while fetching quote requests"
        }


# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()