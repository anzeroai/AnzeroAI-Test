from sqlalchemy.orm import Session
from app.models import PullRequest
from app.github import get_pull_requests

def save_pull_request(
    db: Session,
    repository_id: int,
    pr_data: dict
):
    existing = (
        db.query(PullRequest)
        .filter(PullRequest.github_pr_id == pr_data["github_pr_id"])
        .first()
    )

    if existing:
        return existing

    pull_request = PullRequest(
        github_pr_id=pr_data["github_pr_id"],
        repository_id=repository_id,
        number=pr_data["number"],
        title=pr_data["title"],
        state=pr_data["state"],
        author=pr_data["author"],
        created_at=pr_data["created_at"],
        updated_at=pr_data["updated_at"],
        merged=pr_data["merged"],
        url=pr_data["url"]
    )

    db.add(pull_request)
    db.commit()
    db.refresh(pull_request)

    return pull_request
def get_all_pull_requests(db: Session):

    return db.query(PullRequest).all()


def get_pull_request_by_id(
    db: Session,
    pull_request_id: int
):

    return (
        db.query(PullRequest)
        .filter(PullRequest.id == pull_request_id)
        .first()
    )

def sync_pull_requests(
    db: Session,
    repository
):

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
        "repository": repository.full_name,
        "total_pull_requests": synced
    }