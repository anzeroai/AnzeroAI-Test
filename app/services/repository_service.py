from sqlalchemy.orm import Session

from app.models import Repository


def get_repository_by_github_id(db: Session, github_id: int):

    return (
        db.query(Repository)
        .filter(Repository.github_id == github_id)
        .first()
    )


def save_repository(db: Session, repository_data: dict):

    existing_repository = get_repository_by_github_id(
        db,
        repository_data["id"]
    )

    if existing_repository:
        return None

    repository = Repository(
        github_id=repository_data["id"],
        owner=repository_data["owner"],
        name=repository_data["name"],
        full_name=repository_data["full_name"],
        description=repository_data["description"],
        default_branch=repository_data["default_branch"],
        private=repository_data["private"]
    )

    db.add(repository)
    db.commit()
    db.refresh(repository)

    return repository
def get_all_repositories(db: Session):

    return db.query(Repository).all()
def get_repository_by_id(db: Session, repository_id: int):

    return (
        db.query(Repository)
        .filter(Repository.id == repository_id)
        .first()
    )
def delete_repository(db: Session, repository_id: int):

    repository = (
        db.query(Repository)
        .filter(Repository.id == repository_id)
        .first()
    )

    if repository is None:
        return False

    db.delete(repository)
    db.commit()

    return True