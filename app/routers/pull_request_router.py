from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.services.pull_request_service import (
    save_pull_request,
    get_all_pull_requests,
    get_pull_request_by_id
)
from app.database import get_db
from app.services.repository_service import get_repository_by_id
from app.services.github_service import get_pull_requests
from app.services.pull_request_service import save_pull_request

router = APIRouter()


@router.post("/sync/{repository_id}")
def sync_pull_requests(
    repository_id: int,
    db: Session = Depends(get_db)
):

    repository = get_repository_by_id(
        db,
        repository_id
    )

    if repository is None:
        raise HTTPException(
            status_code=404,
            detail="Repository not found."
        )

    pull_requests = get_pull_requests(
        repository.owner,
        repository.name
    )

    synced = 0

    for pr in pull_requests:

        save_pull_request(
            db,
            repository.id,
            pr
        )

        synced += 1

    return {
        "message": "Pull Requests synchronized successfully.",
        "repository": repository.full_name,
        "total_pull_requests": synced
    }
@router.get("")
def list_pull_requests(
    db: Session = Depends(get_db)
):

    pull_requests = get_all_pull_requests(db)

    return {
        "count": len(pull_requests),
        "pull_requests": pull_requests
    }
@router.get("/{pull_request_id}")
def get_pull_request(
    pull_request_id: int,
    db: Session = Depends(get_db)
):

    pull_request = get_pull_request_by_id(
        db,
        pull_request_id
    )

    if pull_request is None:
        raise HTTPException(
            status_code=404,
            detail="Pull Request not found."
        )

    return pull_request