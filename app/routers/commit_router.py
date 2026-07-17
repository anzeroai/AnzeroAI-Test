from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.commit_service import (
    get_all_commits,
    get_commit_by_id,
    sync_commits as sync_commits_service
)
from app.services.repository_service import get_repository_by_id
from app.services.pull_request_service import get_pull_request_by_id
from app.services.github_service import get_pull_request_commits


router = APIRouter()


@router.post("/sync/{pull_request_id}")
def sync_commits(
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

    return sync_commits(
        db,
        pull_request
    )

@router.get("")
def list_commits(
    db: Session = Depends(get_db)
):

    commits = get_all_commits(db)

    return {
        "count": len(commits),
        "commits": commits
    }

@router.get("/{commit_id}")
def get_commit(
    commit_id: int,
    db: Session = Depends(get_db)
):

    commit = get_commit_by_id(
        db,
        commit_id
    )

    if commit is None:
        raise HTTPException(
            status_code=404,
            detail="Commit not found."
        )

    return commit