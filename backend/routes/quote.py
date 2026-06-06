from fastapi import APIRouter, HTTPException, status
from motor.motor_asyncio import AsyncIOMotorDatabase
from models import QuoteRequest, QuoteRequestCreate
from typing import List
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/quote", tags=["quote"])


@router.post("", response_model=dict)
async def submit_quote_request(quote_data: QuoteRequestCreate, db: AsyncIOMotorDatabase):
    """
    Submit a quote request
    """
    try:
        # Create quote request object
        quote_request = QuoteRequest(**quote_data.dict())
        
        # Insert into database
        result = await db.quote_requests.insert_one(quote_request.dict())
        
        if result.inserted_id:
            logger.info(f"Quote request submitted by {quote_data.email}")
            return {
                "success": True,
                "message": "Quote request received! Our team will contact you within 24 hours.",
                "data": {"id": quote_request.id}
            }
        else:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to submit quote request"
            )
    except Exception as e:
        logger.error(f"Error submitting quote request: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred while processing your request"
        )


@router.get("", response_model=dict)
async def get_quote_requests(db: AsyncIOMotorDatabase):
    """
    Get all quote requests (Admin view)
    """
    try:
        quotes = await db.quote_requests.find().sort("created_at", -1).to_list(1000)
        return {
            "success": True,
            "data": quotes
        }
    except Exception as e:
        logger.error(f"Error fetching quote requests: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred while fetching quote requests"
        )
