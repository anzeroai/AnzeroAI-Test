from sqlalchemy.orm import Session

from app.models import SecurityEvidence


def save_security_evidence(
    db: Session,
    repository_id: int,
    pull_request_id: int,
    commit_id: int,
    changed_file_id: int,
    finding: dict
):

    evidence = SecurityEvidence(

        repository_id=repository_id,

        pull_request_id=pull_request_id,

        commit_id=commit_id,

        changed_file_id=changed_file_id,

        rule_name=finding["rule"],

        severity=finding["severity"],

        confidence=finding.get("confidence", 100)

    )

    db.add(evidence)

    db.commit()

    db.refresh(evidence)

    return evidence


def get_all_evidence(db: Session):

    return db.query(SecurityEvidence).all()


def get_evidence_by_id(
    db: Session,
    evidence_id: int
):

    return (

        db.query(SecurityEvidence)

        .filter(

            SecurityEvidence.id == evidence_id

        )

        .first()

    )


def delete_evidence(
    db: Session,
    evidence_id: int
):

    evidence = get_evidence_by_id(
        db,
        evidence_id
    )

    if evidence:

        db.delete(evidence)

        db.commit()

    return evidence