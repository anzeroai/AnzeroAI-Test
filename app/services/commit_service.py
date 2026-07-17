from sqlalchemy.orm import Session
from app.github import get_commits
from app.models import Commit


def save_commit(
    db: Session,
    pull_request_id: int,
    commit_data: dict
):

    existing = (
        db.query(Commit)
        .filter(Commit.github_sha == commit_data["github_sha"])
        .first()
    )

    if existing:
        return existing

    commit = Commit(
        github_sha=commit_data["github_sha"],
        pull_request_id=pull_request_id,
        author=commit_data["author"],
        message=commit_data["message"],
        committed_at=commit_data["committed_at"],
        url=commit_data["url"]
    )

    db.add(commit)
    db.commit()
    db.refresh(commit)

    return commit
def get_all_commits(db: Session):
    return db.query(Commit).all()


def get_commit_by_id(
    db: Session,
    commit_id: int
):
    return (
        db.query(Commit)
        .filter(Commit.id == commit_id)
        .first()
    )

def sync_commits(
    db: Session,
    pull_request
):

    commits = get_commits(
        pull_request.repository.owner,
        pull_request.repository.name,
        pull_request.number
    )

    synced = 0

    for commit in commits:

        save_commit(
            db,
            pull_request.id,
            commit
        )

        synced += 1

    return {
        "pull_request": pull_request.number,
        "total_commits": synced
    }