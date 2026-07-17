from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class SecurityFeature(Base):

    __tablename__ = "security_features"

    id = Column(Integer, primary_key=True, index=True)

    changed_file_id = Column(
        Integer,
        ForeignKey("changed_files.id")
    )

    feature_type = Column(String)

    node_type = Column(String)

    node_name = Column(String)

    line_number = Column(Integer)

    language = Column(String)

    confidence = Column(Integer)

    changed_file = relationship(
        "ChangedFile",
        back_populates="security_features"
    )