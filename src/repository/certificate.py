from sqlalchemy import UUID, select
from sqlalchemy.exc import SQLAlchemyError

from src.model.enum import CertificationStatus
from src.exceptions import CustomException
from src.model.certification import CertificationClass


class CertificateRepository:

    @staticmethod
    def create_certification(payload, db):
        db.add(payload)
        db.commit()
        db.refresh(payload)
        return payload

    @staticmethod
    def get_active_certificate_by_user_id(user_id : UUID, db):
        return db.execute(
            select(CertificationClass).where(
                CertificationClass.user_id == user_id,
                CertificationClass.certification_status == CertificationStatus.ACTIVE,
                CertificationClass.is_deleted == False
            )
        ).scalars().first()