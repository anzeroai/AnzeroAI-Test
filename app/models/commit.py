from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship

from app.database import Base


class Commit(Base):

    __tablename__ = "commits"

    id = Column(Integer, primary_key=True, index=True)

    github_sha = Column(String, unique=True, nullable=False)

    pull_request_id = Column(
        Integer,
        ForeignKey("pull_requests.id")
    )

    author = Column(String)

    message = Column(String)

    committed_at = Column(DateTime)

    url = Column(String)

    pull_request = relationship(
        "PullRequest",
        back_populates="commits"
    )

    changed_files = relationship(
        "ChangedFile",
        back_populates="commit",
        cascade="all, delete-orphan"
    )