from pydantic import BaseModel
from uuid import UUID

from src.model.enum import PaymentStatus

class BookSlotRequest(BaseModel):
    user_id: UUID
    examination_slot_id: UUID

class UpdateExaminationPaymentRequest(BaseModel):
    user_examination_slot_id: UUID
    payment_status: PaymentStatus

class TakeExaminationRequest(BaseModel):
    user_examination_slot_id: UUID


class RenewRequest(BaseModel):
    user_id: UUID


