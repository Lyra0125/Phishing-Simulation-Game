"""
Admin Dashboard Routes

Contains admin-only API endpoints that require admin privileges to access
"""

from fastapi import APIRouter, Depends, HTTPException, status, Response, File, UploadFile
from sqlalchemy.orm import Session
from typing import List
import logging
import os
import shutil
import uuid

from .. import crud, models, schemas, dependencies
from ..database import get_db

# Configure logging
logger = logging.getLogger(__name__)

# Create admin router, all routes require admin privileges
router = APIRouter(
    prefix="/api/admin",
    tags=["Admin Dashboard"],
    dependencies=[Depends(dependencies.get_current_admin)],  # All routes require admin privileges
    responses={
        404: {"description": "Resource not found"},
        403: {"description": "Insufficient permissions, admin privileges required"}
    }
)

# Define upload directory
UPLOADS_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "static", "uploads")
os.makedirs(UPLOADS_DIR, exist_ok=True)


# Image Upload
@router.post("/upload-image", status_code=status.HTTP_201_CREATED)
async def upload_image(
    file: UploadFile = File(...),
    admin: models.User = Depends(dependencies.get_current_admin)
):
    """
    Upload image for email content
    
    Admins can upload images to be used in email content.
    The image will be saved to the server and a URL will be returned.
    """
    # Check file type
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Invalid file type. Only images are allowed.")

    # Generate a unique filename
    file_extension = os.path.splitext(file.filename)[1]
    unique_filename = f"{uuid.uuid4()}{file_extension}"
    file_path = os.path.join(UPLOADS_DIR, unique_filename)

    try:
        # Save the file
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        logger.info(f"Admin {admin.username} uploaded image: {unique_filename}")
        
        # Return the URL of the uploaded file
        file_url = f"/static/uploads/{unique_filename}"
        return {"url": file_url}

    except Exception as e:
        logger.error(f"Failed to upload image: {e}")
        raise HTTPException(status_code=500, detail="Failed to upload image.")


# Level Management
@router.get("/levels", response_model=List[schemas.LevelResponse])
def get_levels(db: Session = Depends(get_db)):
    """
    Get all levels
    
    Returns a list of all levels in the system, including level ID, name, description, etc.
    """
    logger.info("Admin requested all levels")
    return crud.get_levels(db)


@router.post("/levels", response_model=schemas.LevelResponse, status_code=status.HTTP_201_CREATED)
def create_level(
    level: schemas.LevelCreate, 
    db: Session = Depends(get_db), 
    admin: models.User = Depends(dependencies.get_current_admin)
):
    """
    Create new level
    
    Admins can create new levels, requiring level name, description, order, etc.
    """
    logger.info(f"Admin {admin.username} created new level: {level.name}")
    return crud.create_level(db=db, level=level)


@router.put("/levels/{level_id}", response_model=schemas.LevelResponse)
def update_level(
    level_id: int, 
    level: schemas.LevelCreate, 
    db: Session = Depends(get_db),
    admin: models.User = Depends(dependencies.get_current_admin)
):
    """
    Update level information
    
    Admins can update existing level information, requiring level ID and new data
    """
    logger.info(f"Admin {admin.username} updated level ID={level_id}: {level.name}")
    db_level = crud.update_level(db=db, level_id=level_id, level=level)
    if db_level is None:
        logger.warning(f"Attempted to update non-existent level: ID={level_id}")
        raise HTTPException(status_code=404, detail="Level not found")
    return db_level


@router.delete("/levels/{level_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_level(
    level_id: int, 
    db: Session = Depends(get_db),
    admin: models.User = Depends(dependencies.get_current_admin)
):
    """
    Delete level
    
    Admins can delete levels, which will also delete all emails under that level
    """
    logger.info(f"Admin {admin.username} deleted level ID={level_id}")
    success = crud.delete_level(db=db, level_id=level_id)
    if not success:
        logger.warning(f"Attempted to delete non-existent level: ID={level_id}")
        raise HTTPException(status_code=404, detail="Level not found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)


# Email Management
@router.get("/levels/{level_id}/emails", response_model=List[schemas.EmailAdminResponse])
def get_emails_for_level(
    level_id: int, 
    db: Session = Depends(get_db),
    admin: models.User = Depends(dependencies.get_current_admin)
):
    """
    Get all emails under a level (admin view)
    
    Returns all emails under the specified level, including sensitive information like whether it's a phishing email
    """
    logger.info(f"Admin {admin.username} requested emails for level ID={level_id}")
    emails = crud.get_emails_by_level(db, level_id=level_id)
    if not emails and not crud.get_level(db, level_id):
        logger.warning(f"Level not found: ID={level_id}")
        raise HTTPException(status_code=404, detail="Level not found")
    return emails


@router.post("/emails", response_model=schemas.EmailAdminResponse, status_code=status.HTTP_201_CREATED)
def create_email(
    email: schemas.EmailCreate, 
    db: Session = Depends(get_db),
    admin: models.User = Depends(dependencies.get_current_admin)
):
    """
    Create new email for specified level
    
    Admins can create new emails for specified levels, requiring email subject, content, whether it's phishing, etc.
    """
    logger.info(f"Admin {admin.username} created new email: {email.subject} (Level ID={email.level_id})")
    
    # Verify level exists
    level = crud.get_level(db, level_id=email.level_id)
    if not level:
        logger.warning(f"Attempted to create email for non-existent level: Level ID={email.level_id}")
        raise HTTPException(status_code=404, detail="Level not found")
    
    return crud.create_email(db=db, email=email)


@router.put("/emails/{email_id}", response_model=schemas.EmailAdminResponse)
def update_email(
    email_id: int, 
    email: schemas.EmailUpdate, 
    db: Session = Depends(get_db),
    admin: models.User = Depends(dependencies.get_current_admin)
):
    """
    Update email information
    
    Admins can update email information, requiring email ID and new data
    """
    logger.info(f"Admin {admin.username} updated email ID={email_id}")
    
    # If level_id is updated, verify target level exists
    if email.level_id is not None:
        level = crud.get_level(db, level_id=email.level_id)
        if not level:
            logger.warning(f"Attempted to move email to non-existent level: Level ID={email.level_id}")
            raise HTTPException(status_code=404, detail="Target level not found")
    
    db_email = crud.update_email(db=db, email_id=email_id, email=email)
    if db_email is None:
        logger.warning(f"Attempted to update non-existent email: ID={email_id}")
        raise HTTPException(status_code=404, detail="Email not found")
    return db_email


@router.delete("/emails/{email_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_email(
    email_id: int, 
    db: Session = Depends(get_db),
    admin: models.User = Depends(dependencies.get_current_admin)
):
    """
    Delete email
    
    Admins can delete emails
    """
    logger.info(f"Admin deleted email ID={email_id}")
    success = crud.delete_email(db=db, email_id=email_id)
    if not success:
        logger.warning(f"Attempted to delete non-existent email: ID={email_id}")
        raise HTTPException(status_code=404, detail="Email not found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)


# Statistics
@router.get("/statistics/emails", response_model=List[schemas.EmailStatisticsResponse])
def get_email_error_statistics(
    db: Session = Depends(get_db),
    admin: models.User = Depends(dependencies.get_current_admin)
):
    """
    Get email error rate statistics
    
    Returns judgment count, error count, and error rate for each email, sorted by error rate in descending order
    Admins can use this to understand which email types players most commonly misjudge
    """
    logger.info(f"Admin {admin.username} requested email error rate statistics")
    stats = crud.get_email_statistics(db)
    if not stats:
        return []
    return stats


@router.get("/statistics/overview", response_model=schemas.OverallStatistics)
def get_overall_statistics(
    db: Session = Depends(get_db), 
    admin: models.User = Depends(dependencies.get_current_admin)
):
    """
    Get overall game statistics
    
    Admins use this to view overall game data, including user count, play count, correct rate, etc.
    """
    logger.info(f"Admin {admin.username} requested overall statistics")
    statistics = crud.get_overall_statistics(db)
    return statistics 