from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.services.diff_parser import parse_diff
from app.services.diff_service import save_diff
from app.database import get_db

from app.services.commit_service import get_commit_by_id
from app.services.pull_request_service import get_pull_request_by_id
from app.services.repository_service import get_repository_by_id

from app.services.github_service import get_commit_files

from app.services.changed_file_service import (
    get_all_changed_files,
    get_changed_file_by_id,
    sync_changed_files as sync_changed_files_service
)

router = APIRouter()


@router.post("/sync/{commit_id}")
def sync_changed_files(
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

    pull_request = get_pull_request_by_id(
        db,
        commit.pull_request_id
    )

    repository = get_repository_by_id(
        db,
        pull_request.repository_id
    )

    files = get_commit_files(
        repository.owner,
        repository.name,
        commit.github_sha
    )

    synced = 0

    for file in files:

    # Save Changed File
        changed_file = save_changed_file(
            db,
            commit.id,
            file
        )

        # Parse the Git patch
        diff_data = parse_diff(
            file["patch"]
        )

        # Save Diff
        save_diff(
            db,
            changed_file.id,
            diff_data
        )

        synced += 1
    return {
        "message": "Changed files synchronized successfully.",
        "total_files": synced
    }


@router.get("")
def list_changed_files(
    db: Session = Depends(get_db)
):

    files = get_all_changed_files(db)

    return {
        "count": len(files),
        "changed_files": files
    }


@router.get("/{file_id}")
def get_changed_file(
    file_id: int,
    db: Session = Depends(get_db)
):

    changed_file = get_changed_file_by_id(
        db,
        file_id
    )

    if changed_file is None:
        raise HTTPException(
            status_code=404,
            detail="Changed file not found."
        )

    return changed_file