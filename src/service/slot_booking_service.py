from datetime import datetime, timezone
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from src.repository.certificate import CertificateRepository
from src.repository.user_examination_slot import UserExaminationSlotRepository
from src.service.user import UserService
from src.repository.slot import SlotRepository
from src.exceptions import CustomException
from src.model.enum import (
    CertificationStatus,
    ExaminationType,
    PaymentStatus,
    UserExaminationStatus,
    UserRole,
)
from src.model.slot import ExaminationSlotClass
from src.model.user_examination_slot import UserExaminationSlotClass
from src.model.user_role import UserRoleClass
from src.repository.user_role import UserRoleRepository

class BookingPrivateMethods:

    @staticmethod
    def _get_user_roles(user_id: UUID, db: Session):
        roles = UserRoleRepository.get_user_roles_by_user_id(user_id, db)
        return [role.user_role for role in roles]

    @staticmethod
    def _user_has_active_certificate(user_id: UUID, db: Session):
        certificate = CertificateRepository.get_active_certificate_by_user_id(user_id , db)
        return certificate is not None


class SlotBookingService:

    @staticmethod
    def book_slot(user_id: UUID, examination_slot_id: UUID, db: Session):
        print(user_id)
        slot = SlotRepository.get_slot(examination_slot_id, db)

        if not slot:
            raise CustomException.NotFoundError("ExaminationSlot")

        if slot.examination_slot_available_capacity <= 0:
            raise CustomException.BadRequestError("No available capacity for this slot.")

        other_bookings = UserExaminationSlotRepository.get_booking_by_user_id(user_id, db)
        if other_bookings:
            raise CustomException.AlreadyExistsError("An Active Booking for your user_id")
        existing = UserExaminationSlotRepository.slot_booking_exists(user_id, examination_slot_id, db)
        if existing:
            raise CustomException.BadRequestError("You have already booked this slot.")

        roles = BookingPrivateMethods._get_user_roles(user_id, db)
        has_active_certificate = BookingPrivateMethods._user_has_active_certificate(user_id, db)

        exam_type = ExaminationType.REASSESSMENT if has_active_certificate else ExaminationType.ASSESSMENT

        if exam_type == ExaminationType.ASSESSMENT and UserRole.CANDIDATE not in roles:
            user_role_exists = UserService.get_user_role_by_user_id(user_id, db)
            if user_role_exists:
                user_role_exists.is_deleted = True
            payload = UserRoleClass(
                user_id=user_id, 
                user_role=UserRole.CANDIDATE
            )
            
            UserRoleRepository.temporary_register_role(payload, db)

        slot_booking = UserExaminationSlotClass(
            examination_slot_id=examination_slot_id,
            user_id=user_id,
            examination_type=exam_type,
            user_examination_status=UserExaminationStatus.SCHEDULED,
            payment_status=PaymentStatus.PENDING,
        )
        
        slot_booked = UserExaminationSlotRepository.register_examination_slot_booking(slot, slot_booking, db)

        return {
            "message": "Slot booked successfully. Please complete payment to confirm your exam.",
            "user_examination_slot_id": str(slot_booked.user_examination_slot_id),
            "examination_type": exam_type.value,
            "payment_status": slot_booked.payment_status.value,
            "slot_date": str(slot_booked.examination_slot.examination_date),
            "slot_start_time": str(slot_booked.examination_slot.examination_slot_start_time),
            "slot_end_time": str(slot_booked.examination_slot.examination_slot_end_time)
        }
