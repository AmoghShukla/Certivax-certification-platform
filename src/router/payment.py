from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from uuid import UUID

from src.schema.moc import MocPaymentRequest
from src.service.payment_service import MocPaymentService
from src.database.Session import get_db

router = APIRouter(prefix='/payment', tags=['Payment'])

@router.patch('/complete_payment_moc')
def complete_payment_moc(payment_request : MocPaymentRequest, db : Session = Depends(get_db)):
    return MocPaymentService.make_moc_payment_item(payment_request, db)