from uuid import UUID

from fastapi import APIRouter, Depends

from src.dependencies.rbac import get_current_user
from src.service.payment_service import ExaminationPaymentService
from src.service.take_examination import TakeExaminationService
from src.service.slot_booking_service import SlotBookingService
from src.schema.examination import BookSlotRequest, RenewRequest, TakeExaminationRequest, UpdateExaminationPaymentRequest
from src.model.enum import ExaminationType, PaymentStatus
from src.schema.examination_slot import ExaminationCreate, ExaminationResponse
from sqlalchemy.orm import Session
from src.service.examination_slot import ExaminationService
from src.database.Session import get_db


router = APIRouter(prefix='/user_examination', tags=['User_Examination'])


@router.post("/book_slot/{examination_slot_id}")
def book_slot(examination_slot_id: UUID, db: Session = Depends(get_db), user=Depends(get_current_user) ):
    return SlotBookingService.book_slot(user['user_id'], examination_slot_id, db)

@router.patch("/update_examination_payment")
def update_examination_payment(user = Depends(get_current_user), db: Session = Depends(get_db)):
    return ExaminationPaymentService.update_examination_payment_status(
        user, PaymentStatus.COMPLETED, db
    )
@router.post("/take_examination")
def take_examination(user = Depends(get_current_user), db: Session = Depends(get_db)):
    return TakeExaminationService.take_examination(user, db)
