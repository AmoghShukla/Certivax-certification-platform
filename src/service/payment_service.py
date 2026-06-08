
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from src.repository.moc import MocRepository
from src.service.moc import MocService
from src.repository.user_examination_slot import UserExaminationSlotRepository
from src.exceptions import CustomException
from src.model.enum import PaymentStatus


class ExaminationPaymentService:

    @staticmethod
    def update_examination_payment_status(
        user,
        new_status: PaymentStatus,
        db: Session,
    ) :
        user_examination_slot = UserExaminationSlotRepository.get_booking_by_user_id(user['user_id'], db)
        user_examination_slot_id = user_examination_slot.user_examination_slot_id
        booked_slot = UserExaminationSlotRepository.get_user_examination_slot_by_id(user_examination_slot_id, db)
        if not booked_slot:
            raise CustomException.NotFoundError("Booked Slot")

        booked_slot.payment_status = new_status
        db.commit()
        db.refresh(booked_slot)

        return {
            "user_examination_slot_id": str(booked_slot.user_examination_slot_id),
            "payment_status": booked_slot.payment_status.value,
            "message": "Payment status updated successfully.",
        }

class MocPaymentService:

    @staticmethod
    def make_moc_payment_item(
        payload, 
        db: Session
        ):
        moc_id = payload.moc_id
        portal_payment = payload.portal_payment
        examination_payment = payload.portal_payment
        certificate_payment = payload.certificate_payment

        moc = MocRepository.get_moc_by_id(moc_id, db)
        if not moc:
            raise CustomException.NotFoundError("MOC")
        
        payment= moc.payment
        if not payment:
            raise CustomException.NotFoundError("Payment record for MOC")
        
        if portal_payment is not None:
            payment.portal_payment_status = portal_payment
        if examination_payment is not None:
            payment.examination_payment_status = examination_payment
        if certificate_payment is not None:
            payment.certificate_payment_status = certificate_payment
        
        all_done = (
	        payment.portal_payment_status
	        and payment.examination_payment_status
	        and payment.certificate_payment_status
	    )
        Moc_Payment_Status = MocRepository.make_moc_payment(payment, all_done, db)
	
        MocService.change_moc_status(moc_id, db)
        
        return {
	        "moc_id": str(moc_id),
	        "portal_payment": payment.portal_payment_status,
	        "examination_payment": payment.examination_payment_status,
	        "certificate_payment": payment.certificate_payment_status,
	        "payment_overall_status": payment.payment_status.value,
	    }