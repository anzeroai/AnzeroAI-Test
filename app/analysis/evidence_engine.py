from sqlalchemy.orm import Session

from app.services.security_evidence_service import (
    save_security_evidence
)


def save_findings(
    db: Session,
    repository,
    pull_request,
    commit,
    changed_file,
    findings
):

    saved = 0

    for finding in findings:

        save_security_evidence(

            db=db,

            repository_id=repository.id,

            pull_request_id=pull_request.id,

            commit_id=commit.id,

            changed_file_id=changed_file.id,

            finding=finding

        )

        saved += 1

    return saved