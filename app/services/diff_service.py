from sqlalchemy.orm import Session

from app.models import Diff


def save_diff(
    db: Session,
    changed_file_id: int,
    diff_data: dict
):

    existing = (
        db.query(Diff)
        .filter(
            Diff.changed_file_id == changed_file_id
        )
        .first()
    )

    if existing:
        return existing

    diff = Diff(

        changed_file_id=changed_file_id,

        raw_diff=diff_data["raw_diff"],

        added_lines=diff_data["added_lines"],

        deleted_lines=diff_data["deleted_lines"],

        context_lines=diff_data["context_lines"]

    )

    db.add(diff)

    db.commit()

    db.refresh(diff)

    return diff


def get_all_diffs(db: Session):

    return db.query(Diff).all()


def get_diff_by_id(
    db: Session,
    diff_id: int
):

    return (
        db.query(Diff)
        .filter(Diff.id == diff_id)
        .first()
    )