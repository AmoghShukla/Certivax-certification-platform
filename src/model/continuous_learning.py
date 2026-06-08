from uuid import uuid4
from sqlalchemy import UUID, Boolean, Column, Enum as SQLAlchemyEnum, ForeignKey, Integer, Date
from sqlalchemy.orm import relationship

from src.model.enum import ProcessStatus
from src.core.mixins import AuditTrailMixin
from src.database.Base import base

class ContinuousLearningClass(AuditTrailMixin, base):
    __tablename__ = "ContinuousLearningTable"

    cl_id = Column(UUID(as_uuid=True), default=uuid4, primary_key=True, index=True)
    moc_id = Column(
        UUID(as_uuid=True), 
        ForeignKey("MocTable.moc_id", ondelete="CASCADE"), 
        index=True, 
        nullable=False
        )
    upload_proof = Column(Boolean, default=False, nullable=False)
    certification_proof = Column(Boolean, default=False, nullable=False)
    cl_status = Column(SQLAlchemyEnum(ProcessStatus), default=ProcessStatus.INCOMPLETE , nullable=False)

    moc = relationship("MocClass", back_populates="continuous_learning")
