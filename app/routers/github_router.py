from app.services.repository_service import (
    save_repository,
    get_all_repositories,
    get_repository_by_id,
    delete_repository
)

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import RepositoryRequest
from app.services.github_service import get_repository
from app.services.repository_service import save_repository

router = APIRouter()


@router.post("/connect")
def connect_repository(
    request: RepositoryRequest,
    db: Session = Depends(get_db)
):

    repository_data = get_repository(
        request.owner,
        request.repo
    )

    repository = save_repository(
        db,
        repository_data
    )

    if repository is None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Repository already registered."
        )

    return {
        "message": "Repository connected successfully",
        "repository": {
            "id": repository.id,
            "github_id": repository.github_id,
            "owner": repository.owner,
            "name": repository.name,
            "full_name": repository.full_name,
            "description": repository.description,
            "default_branch": repository.default_branch,
            "private": repository.private
        }
    }
@router.get("")
def list_repositories(
    db: Session = Depends(get_db)
):

    repositories = get_all_repositories(db)

    return {
        "count": len(repositories),
        "repositories": repositories
    }
@router.get("/{repository_id}")
def get_repository_details(
    repository_id: int,
    db: Session = Depends(get_db)
):

    repository = get_repository_by_id(
        db,
        repository_id
    )

    if repository is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Repository not found."
        )

    return repository
@router.delete("/{repository_id}")
def remove_repository(
    repository_id: int,
    db: Session = Depends(get_db)
):

    deleted = delete_repository(
        db,
        repository_id
    )

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Repository not found."
        )

    return {
        "message": "Repository deleted successfully."
    }
