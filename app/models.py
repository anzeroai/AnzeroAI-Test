from sqlalchemy import Column,Integer,String,Boolean
from app.database import Base
from sqlalchemy import ForeignKey, DateTime
from sqlalchemy.orm import relationship

class Repository(Base):

    __tablename__="repositories"

    id=Column(Integer,primary_key=True,index=True)

    github_id=Column(Integer,unique=True)

    owner=Column(String)

    name=Column(String)

    full_name=Column(String)

    description=Column(String)

    default_branch=Column(String)

    private=Column(Boolean)
    pull_requests = relationship("PullRequest",back_populates="repository")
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