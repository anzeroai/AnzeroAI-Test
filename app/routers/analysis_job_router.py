from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db

from app.services.analysis_job_service import (
    create_job
)

router = APIRouter()


@router.post("/{repository_id}")
def create_analysis_job(
    repository_id: int,
    db: Session = Depends(get_db)
):

    return create_job(
        db,
        repository_id
    )