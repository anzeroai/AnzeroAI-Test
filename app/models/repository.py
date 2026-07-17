from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import relationship

from app.database import Base


class Repository(Base):

    __tablename__ = "repositories"

    id = Column(Integer, primary_key=True, index=True)

    github_id = Column(Integer, unique=True)

    owner = Column(String)

    name = Column(String)

    full_name = Column(String)

    description = Column(String)

    default_branch = Column(String)

    private = Column(Boolean)

    pull_requests = relationship(
        "PullRequest",
        back_populates="repository",
        cascade="all, delete-orphan"
    )