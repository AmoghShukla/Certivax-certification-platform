from sqlalchemy import UUID, select

from src.model.enum import PaymentStatus, UserExaminationStatus
from src.model.user_examination_slot import UserExaminationSlotClass


class UserExaminationSlotRepository:

    @staticmethod
    def register_examination_slot_booking(slot, payload, db):
        if not isinstance(payload, UserExaminationSlotClass):
            new_payload = UserExaminationSlotClass(
                examination_slot_id = payload.examination_slot_id,
                user_id = payload.user_id,
            )
        else:
            new_payload = payload
        db.add(new_payload)
        slot.examination_slot_available_capacity -= 1
        db.commit()
        db.refresh(new_payload)
        return new_payload

    @staticmethod
    def slot_booking_exists(user_id : UUID, examination_slot_id : UUID, db):
        return db.execute(
            select(UserExaminationSlotClass)
            .where(
                UserExaminationSlotClass.user_id == user_id,
                UserExaminationSlotClass.examination_slot_id == examination_slot_id,
                UserExaminationSlotClass.user_examination_status == UserExaminationStatus.PENDING, 
                UserExaminationSlotClass.is_deleted == False
            )
        ).scalars().first()

    @staticmethod
    def get_booking_by_user_id(user_id : UUID, db):
        return db.execute(
            select(UserExaminationSlotClass)
            .where(
                UserExaminationSlotClass.user_id == user_id,
                UserExaminationSlotClass.is_deleted == False,
                UserExaminationSlotClass.user_examination_status == UserExaminationStatus.SCHEDULED
            )
        ).scalars().first()
    
    @staticmethod
    def get_user_examination_slot_by_id(user_examination_slot_id, db):
        return db.execute(
            select(UserExaminationSlotClass)
            .where(
                UserExaminationSlotClass.user_examination_slot_id == user_examination_slot_id,
                UserExaminationSlotClass.is_deleted == False 
            )
        ).scalars().first()