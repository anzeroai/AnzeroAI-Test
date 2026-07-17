from sqlalchemy import Column, Integer, Text, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class Diff(Base):

    __tablename__ = "diffs"

    id = Column(Integer, primary_key=True, index=True)

    changed_file_id = Column(
        Integer,
        ForeignKey("changed_files.id")
    )

    raw_diff = Column(Text)

    added_lines = Column(Integer)

    deleted_lines = Column(Integer)

    context_lines = Column(Integer)

    changed_file = relationship(
        "ChangedFile",
        back_populates="diff"
    )