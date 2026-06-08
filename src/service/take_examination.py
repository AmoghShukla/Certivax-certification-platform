from datetime import date, timedelta
from uuid import UUID

from fastapi.responses import JSONResponse
from fastapi import status
from sqlalchemy import select
from sqlalchemy.orm import Session

from src.repository.cycle import CycleRepository
from src.repository.moc import MocRepository
from src.repository.certificate import CertificateRepository
from src.repository.user_examination_slot import UserExaminationSlotRepository
from src.exceptions import CustomException
from src.model.certification import CertificationClass
from src.model.continuous_learning import ContinuousLearningClass
from src.model.cycle import CycleClass
from src.model.enum import (
    CertificationStatus,
    CycleStatus,
    ExaminationType,
    MocStatus,
    PaymentStatus,
    UserExaminationStatus,
    UserRole,
)
from src.model.licensure import LicensureClass
from src.model.moc import MocClass
from src.model.payment import PaymentClass
from src.model.user_examination_slot import UserExaminationSlotClass
from src.model.user_role import UserRoleClass
from src.repository.user import UserRepository
from src.repository.user_role import UserRoleRepository

THREE_YEARS_DAYS = 365 * 3

class TakeExaminationPrivateMethods:

    @staticmethod
    def _replace_role(user_id: UUID, old_role: UserRole, new_role: UserRole, db: Session) -> None:
        existing = UserRoleRepository.get_userrole_by_user_id_and_role(user_id, old_role, db)
        if existing:
            existing.is_deleted = True
        UserRoleRepository.replace_role(user_id, new_role ,db)


    def _create_new_moc_for_new_cycle(cycle_id: UUID, db: Session):
        moc = MocClass(cycle_id=cycle_id, moc_status=MocStatus.INCOMPLETE)
        return MocRepository._create_new_moc_for_new_cycle(moc, db)


class TakeExaminationService:

    @staticmethod
    def take_examination(user, db: Session):
        user_examination_slot = UserExaminationSlotRepository.get_booking_by_user_id(user['user_id'], db)
        user_examination_slot_id = user_examination_slot.user_examination_slot_id
        booking = UserExaminationSlotRepository.get_user_examination_slot_by_id(user_examination_slot_id, db)

        if not booking:
            raise CustomException.NotFoundError("UserExaminationSlot")

        if booking.payment_status != PaymentStatus.COMPLETED:
            raise CustomException.BadRequestError(
                "Examination payment not completed. Please complete payment before taking the exam."
            )

        if booking.user_examination_status == UserExaminationStatus.COMPLETED:
            raise CustomException.BadRequestError("Examination has already been taken.")

        user_id = booking.user_id

        booking.user_examination_status = UserExaminationStatus.COMPLETED

        if booking.examination_type == ExaminationType.ASSESSMENT:
            TakeExaminationPrivateMethods._replace_role(user_id, UserRole.CANDIDATE, UserRole.DIPLOMATE, db)
        else:
            pass

        today = date.today()
        valid_until = today + timedelta(days=THREE_YEARS_DAYS)

        existing_certificate = CertificateRepository.get_active_certificate_by_user_id(user_id, db)
        if existing_certificate:
            existing_certificate.renewal_count += 1
            existing_certificate.valid_until=valid_until
        else:
            new_certification = CertificationClass(
                user_id=user_id,
                renewal_count=0,
                issued_date=today,
                valid_until=valid_until,
                certification_status=CertificationStatus.ACTIVE,
            )
            existing_certificate = CertificateRepository.create_certification(new_certification, db)

        cycle_number = existing_certificate.renewal_count + 1
        # existing_cycle = CycleRepository.get_cycle_by_certification_id(existing_certificate.certification_id, db):
        cycle = CycleClass(
            user_id=user_id,
            certification_id=existing_certificate.certification_id,
            cycle_number=cycle_number,
            start_date=today,
            end_date=valid_until,
            cycle_status=CycleStatus.ACTIVE,
        )
        new_cycle = CycleRepository.create_cycle(cycle, db)

        TakeExaminationPrivateMethods._create_new_moc_for_new_cycle(new_cycle.cycle_id, db)

        db.commit()

        content = {
            "message": "Examination completed successfully.",
            "user_id": str(user_id),
            "certification_id": str(existing_certificate.certification_id),
            "cycle_id": str(cycle.cycle_id),
            "cycle_number": cycle_number,
            "issued_date": str(today),
            "valid_until": str(valid_until)
        }

        return JSONResponse(
            content = content,
            status_code = status.HTTP_201_CREATED
        )
