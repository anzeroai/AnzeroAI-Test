from sqlalchemy.orm import Session
from app.github import get_commit_files
from app.models import ChangedFile


def save_changed_file(
    db: Session,
    commit_id: int,
    file_data: dict
):

    existing = (
        db.query(ChangedFile)
        .filter(
            ChangedFile.commit_id == commit_id,
            ChangedFile.filename == file_data["filename"]
        )
        .first()
    )

    if existing:
        return existing

    changed_file = ChangedFile(

        commit_id=commit_id,

        filename=file_data["filename"],

        status=file_data["status"],

        additions=file_data["additions"],

        deletions=file_data["deletions"],

        changes=file_data["changes"],

        patch=file_data["patch"],

        extension=file_data["extension"],

        language=file_data["language"]

    )

    db.add(changed_file)

    db.commit()

    db.refresh(changed_file)

    return changed_file


def get_all_changed_files(db: Session):

    return db.query(ChangedFile).all()


def get_changed_file_by_id(
    db: Session,
    file_id: int
):

    return (
        db.query(ChangedFile)
        .filter(
            ChangedFile.id == file_id
        )
        .first()
    )
def sync_changed_files(
    db: Session,
    commit
):

    pull_request = commit.pull_request

    repository = pull_request.repository

    files = get_commit_files(
        repository.owner,
        repository.name,
        commit.github_sha
    )

    synced = 0

    for file in files:

        save_changed_file(
            db,
            commit.id,
            file
        )

        synced += 1

    return {
        "commit": commit.github_sha,
        "total_files": synced
    }