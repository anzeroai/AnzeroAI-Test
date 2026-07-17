from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.sql import func

from app.database import Base


class SecurityEvidence(Base):

    __tablename__ = "security_evidence"

    id = Column(Integer, primary_key=True, index=True)

    repository_id = Column(
        Integer,
        ForeignKey("repositories.id")
    )

    pull_request_id = Column(
        Integer,
        ForeignKey("pull_requests.id")
    )

    commit_id = Column(
        Integer,
        ForeignKey("commits.id")
    )

    changed_file_id = Column(
        Integer,
        ForeignKey("changed_files.id")
    )

    rule_name = Column(String)

    severity = Column(String)

    confidence = Column(Integer)

    created_at = Column(
        DateTime,
        server_default=func.now()
    )