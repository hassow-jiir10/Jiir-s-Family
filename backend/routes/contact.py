from fastapi import APIRouter, HTTPException, status
from motor.motor_asyncio import AsyncIOMotorDatabase
from models import ContactSubmission, ContactSubmissionCreate
from typing import List
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/contact", tags=["contact"])


@router.post("", response_model=dict)
async def submit_contact_form(contact_data: ContactSubmissionCreate, db: AsyncIOMotorDatabase):
    """
    Submit a contact form
    """
    try:
        # Create contact submission object
        contact_submission = ContactSubmission(**contact_data.dict())
        
        # Insert into database
        result = await db.contact_submissions.insert_one(contact_submission.dict())
        
        if result.inserted_id:
            logger.info(f"Contact form submitted by {contact_data.email}")
            return {
                "success": True,
                "message": "Thank you for contacting us! We will get back to you soon.",
                "data": {"id": contact_submission.id}
            }
        else:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to submit contact form"
            )
    except Exception as e:
        logger.error(f"Error submitting contact form: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred while processing your request"
        )


@router.get("", response_model=dict)
async def get_contact_submissions(db: AsyncIOMotorDatabase):
    """
    Get all contact submissions (Admin view)
    """
    try:
        submissions = await db.contact_submissions.find().sort("created_at", -1).to_list(1000)
        return {
            "success": True,
            "data": submissions
        }
    except Exception as e:
        logger.error(f"Error fetching contact submissions: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred while fetching submissions"
        )
