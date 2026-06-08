from fastapi import APIRouter, Depends
from uuid import UUID
from sqlalchemy.orm import Session

from src.database.Session import get_db
from src.model.enum import PaymentStatus
from src.service.payment_service import ExaminationPaymentService
from src.service.slot_booking_service import SlotBookingService
from src.schema.examination import BookSlotRequest, UpdateExaminationPaymentRequest

router = APIRouter(prefix='/Booking', tags=['Booking'])

@router.post("/book_slot")
def book_slot(payload: BookSlotRequest, db: Session = Depends(get_db)):
    return SlotBookingService.book_slot(payload.user_id, payload.examination_slot_id, db)

@router.patch("/make_examination_payment/{user_examination_slot_id}")
def make_examination_payment(user_examination_slot_id: UUID, db: Session = Depends(get_db)):
    return ExaminationPaymentService.update_examination_payment_status(
        user_examination_slot_id, PaymentStatus.COMPLETED, db
    )
