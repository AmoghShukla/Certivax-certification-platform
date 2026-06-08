from sqlalchemy import Boolean, Column, UUID, DateTime, Enum as SQLAlchemyEnum, ForeignKey, Integer, String
from uuid import uuid4

from sqlalchemy.orm import Relationship, relationship
from src.core.mixins import AuditTrailMixin
from src.database.Base import base
from .enum import UserRole
from datetime import UTC, datetime, timezone
from .user import UserClass

class UserRoleClass(AuditTrailMixin, base):
    __tablename__="UserRoleTable"

    userrole_id = Column(UUID(as_uuid=True), default=uuid4, primary_key=True, index=True)
    user_id = Column(UUID, ForeignKey('UserTable.user_id', ondelete="CASCADE"), index=True, nullable=False)
    user_role = Column(SQLAlchemyEnum(UserRole), default=UserRole.USER)

    user = relationship("UserClass", back_populates="roles")