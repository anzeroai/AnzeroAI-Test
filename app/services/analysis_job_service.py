from sqlalchemy.orm import Session

from app.models import AnalysisJob


def create_job(
    db: Session,
    repository_id: int
):

    job = AnalysisJob(

        repository_id=repository_id,

        status="RUNNING",

        progress=0

    )

    db.add(job)

    db.commit()

    db.refresh(job)

    return job


def update_progress(
    db: Session,
    job,
    progress
):

    job.progress = progress

    db.commit()


def complete_job(
    db: Session,
    job,
    findings,
    changed_files
):

    from datetime import datetime

    job.status = "COMPLETED"

    job.progress = 100

    job.findings = findings

    job.changed_files = changed_files

    job.completed_at = datetime.utcnow()

    db.commit()