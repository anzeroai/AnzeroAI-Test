from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db

from app.analysis.repository_analyzer import (
    analyze_repository
)

router = APIRouter()


@router.post("/{repository_id}/analyze")
def analyze(
    repository_id: int,
    db: Session = Depends(get_db)
):

    return analyze_repository(
        db,
        repository_id
    )