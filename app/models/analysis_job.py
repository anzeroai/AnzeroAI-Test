from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.sql import func

from app.database import Base


class AnalysisJob(Base):

    __tablename__ = "analysis_jobs"

    id = Column(Integer, primary_key=True, index=True)

    repository_id = Column(
        Integer,
        ForeignKey("repositories.id")
    )

    status = Column(String)

    progress = Column(Integer)

    started_at = Column(
        DateTime,
        server_default=func.now()
    )

    completed_at = Column(
        DateTime,
        nullable=True
    )

    findings = Column(Integer, default=0)

    changed_files = Column(Integer, default=0)