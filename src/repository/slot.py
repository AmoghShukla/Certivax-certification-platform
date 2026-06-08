from sqlalchemy import select

from src.model.slot import ExaminationSlotClass


class SlotRepository:

    @staticmethod
    def get_slot(examination_slot_id, db):
        return db.execute(
                select(ExaminationSlotClass)
                .where(
                    ExaminationSlotClass.examination_slot_id == examination_slot_id,
                    ExaminationSlotClass.is_deleted == False
                )
            ).scalars().first()