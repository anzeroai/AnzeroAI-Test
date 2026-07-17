from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import relationship

from app.database import Base


class PullRequest(Base):

    __tablename__ = "pull_requests"

    id = Column(Integer, primary_key=True, index=True)

    github_pr_id = Column(Integer, unique=True)

    repository_id = Column(
        Integer,
        ForeignKey("repositories.id")
    )

    number = Column(Integer)

    title = Column(String)

    state = Column(String)

    author = Column(String)

    created_at = Column(DateTime)

    updated_at = Column(DateTime)

    merged = Column(Boolean)

    url = Column(String)

    repository = relationship(
        "Repository",
        back_populates="pull_requests"
    )

    commits = relationship(
        "Commit",
        back_populates="pull_request",
        cascade="all, delete-orphan"
    )