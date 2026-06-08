from uuid import uuid4
from sqlalchemy import UUID, Column, Date, Enum as SQLAlchemyEnum, ForeignKey, Integer
from sqlalchemy.orm import Relationship, relationship

from src.model.enum import CertificationStatus
from src.core.mixins import AuditTrailMixin
from src.database.Base import base

class CertificationClass(AuditTrailMixin, base):
    __tablename__ = "CertificationTable"

    certification_id = Column(UUID(as_uuid=True), default=uuid4, primary_key=True, index=True)
    user_id = Column(
        UUID(as_uuid = True), 
        ForeignKey('UserTable.user_id'),
        nullable=False, 
        index=True
        )
    issued_date = Column(Date, nullable=False)
    valid_until = Column(Date, nullable=False)           
    renewal_count = Column(Integer, default=0, nullable=False)  
    certification_status = Column(
        SQLAlchemyEnum(CertificationStatus),
        default=CertificationStatus.ACTIVE,
        nullable=False,
    )

    user = relationship("UserClass", back_populates="certification")
    cycles = relationship("CycleClass", back_populates="certification", cascade="all, delete-orphan")


     
    

    