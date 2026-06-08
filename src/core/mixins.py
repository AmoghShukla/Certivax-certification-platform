from datetime import datetime, timezone
from sqlalchemy import Boolean, Column, DateTime


class AuditTrailMixin:

    created_at = Column(DateTime(timezone=True), default= lambda : datetime.now(timezone.utc), nullable=False)
    updated_at = Column(DateTime, default=datetime.now(timezone.utc), onupdate=datetime.now(timezone.utc), nullable=False)
    is_deleted = Column(Boolean, default=False)