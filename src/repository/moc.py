from datetime import datetime, timezone

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session
from sqlalchemy import UUID, select

from src.model.continuous_learning import ContinuousLearningClass
from src.model.licensure import LicensureClass
from src.model.payment import PaymentClass
from src.model.enum import PaymentStatus, ProcessStatus
from src.core.config import settings
from src.core.security import Security
from src.exceptions import CustomException
from src.model import MocClass, CycleClass, UserClass, UserRoleClass


class MocRepository:

    @staticmethod
    def create_moc(payload, db):
        try:
            if not isinstance(payload, MocClass):
                new_payload = MocClass(
                  cycle_id = payload.cycle_id   
                )
            else:
                new_payload = payload
            
            db.add(new_payload)
            db.commit()
            db.refresh(new_payload)
            return new_payload
        
        except SQLAlchemyError as e:
            raise CustomException.RepositoryError('Error While Creating MOC')

    @staticmethod
    def get_moc_by_id(moc_id : UUID, db : Session):
        return db.execute(
            select(MocClass)
            .where(
                MocClass.moc_id == moc_id
            )
        ).scalars().first() 

    @staticmethod
    def get_moc_by_status(moc_status, page_no, db):
            try:
                offset = (page_no - 1) * settings.LIMIT
                return db.execute(
                    select(MocClass)
                    .where(
                        MocClass.moc_status == moc_status
                    )
                    .limit(settings.LIMIT)
                    .offset(offset)
                ).scalars().all()
            except SQLAlchemyError as e:
                raise CustomException.NotFoundError(f'{moc_status} ')
    
    @staticmethod
    def get_moc_by_cycle_id(cycle_id, db):
            try:
                return db.execute(
                    select(MocClass)
                    .where(
                        MocClass.cycle_id == cycle_id
                    )
                ).scalars().all()
            except SQLAlchemyError as e:
                raise CustomException.NotFoundError(f'Not found Moc with Cycle id : {cycle_id} ')
    
    @staticmethod
    def make_moc_payment(payment, all_done, db):
        payment.payment_status = ProcessStatus.COMPLETED if all_done else PaymentStatus.PENDING
        db.commit()
        db.refresh(payment)
        return payment
    
    @staticmethod
    def change_moc_status(moc, new_status, db):
        moc.moc_status = new_status
        db.commit()

    @staticmethod
    def change_moc_subcomponents_status(payload, db):
        db.commit()
        db.refresh(payload)
    
    @staticmethod
    def _create_new_moc_for_new_cycle(moc, db):
        db.add(moc)
        db.flush()

        db.add(PaymentClass(moc_id=moc.moc_id))
        db.add(LicensureClass(moc_id=moc.moc_id))
        db.add(ContinuousLearningClass(moc_id=moc.moc_id))
        return moc