from sqlalchemy import Column, Integer, String, ForeignKey, Text
from sqlalchemy.orm import relationship

from app.database import Base


class ChangedFile(Base):

    __tablename__ = "changed_files"

    id = Column(Integer, primary_key=True, index=True)

    commit_id = Column(
        Integer,
        ForeignKey("commits.id")
    )

    filename = Column(String, nullable=False)

    status = Column(String)

    additions = Column(Integer)

    deletions = Column(Integer)

    changes = Column(Integer)

    patch = Column(Text)

    extension = Column(String)

    language = Column(String)

    commit = relationship(
        "Commit",
        back_populates="changed_files"
    )

    diff = relationship(
        "Diff",
        back_populates="changed_file",
        uselist=False,
        cascade="all, delete-orphan"
    )

    security_features = relationship(
        "SecurityFeature",
        back_populates="changed_file",
        cascade="all, delete-orphan"
    )