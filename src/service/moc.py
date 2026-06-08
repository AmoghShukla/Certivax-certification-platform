from src.repository.cycle import CycleRepository
from src.model.cycle import CycleClass
from src.model.continuous_learning import ContinuousLearningClass
from src.model.licensure import LicensureClass
from src.model.payment import PaymentClass
from src.model.enum import CycleStatus, MocStatus, PaymentStatus
from src.repository.moc import MocRepository
from src.schema import MocRequest
from src.exceptions import CustomException
from src.model import MocClass
from uuid import UUID

from sqlalchemy.orm import Session
from datetime import date, datetime, timedelta, timezone
from fastapi import status
from fastapi.responses import JSONResponse


class MocPrivateMethods:

    def _all_moc_items_status(moc: MocClass):
        p: PaymentClass = moc.payment
        l: LicensureClass = moc.licensure
        cl: ContinuousLearningClass = moc.continuous_learning

        if not p or not l or not cl:
            return False

        return all([
            p.portal_payment_status,
            p.examination_payment_status,
            p.certificate_payment_status,
            l.upload_license,
            l.upload_moc,
            l.upload_marksheet,
            cl.upload_proof,
            cl.certification_proof,
        ])

class MocService:
    
    @staticmethod
    def create_moc(cycle_id : UUID , db : Session):
        moc = MocClass(cycle_id = cycle_id)
        return MocRepository.create_moc(moc, db)
	
    @staticmethod
    def get_moc_by_moc_id(moc_id : UUID, db : Session):
        moc = MocRepository.get_moc_by_id(moc_id, db)
        if not moc:
            raise CustomException.NotFoundError(f"Moc with moc_id : {moc_id}")
        return moc
        
    @staticmethod
    def get_moc_by_status(moc_status, page_no : int, db : Session):
        moc =  MocRepository.get_moc_by_status(moc_status, page_no, db)
        if not moc:
            raise CustomException.NotFoundError('MOC')
        return moc
    
    @staticmethod
    def get_moc_by_cycle_id(cycle_id : UUID, db : Session):
        moc =  MocRepository.get_moc_by_cycle_id(cycle_id, db)
        if not moc:
            raise CustomException.NotFoundError(f'MOC for cycle_id : {cycle_id} ')
        return moc
    
    @staticmethod
    def change_moc_status(moc_id: UUID, db: Session):
        moc = MocRepository.get_moc_by_id(moc_id, db)
        if not moc:
            raise CustomException.NotFoundError("MOC")

        cycle = moc.cycle
        if not cycle:
            raise CustomException.NotFoundError("Cycle for MOC")

        today = date.today()

        if not MocPrivateMethods._all_moc_items_status(moc):
            new_status = MocStatus.INCOMPLETE
        else:
            deadline = cycle.end_date               
            grace = cycle.end_date + timedelta(days=365)  

            if today <= deadline:
                new_status = MocStatus.PUNCTUAL
            elif today <= grace:
                new_status = MocStatus.DELAYED
            else:
                new_status = MocStatus.DANGEROUSLY_DELAYED

        MocRepository.change_moc_status(moc, new_status, db)

        MocService.change_cycle_status(cycle, db)
        return new_status
    
    @staticmethod
    def change_cycle_status(cycle: CycleClass, db: Session):
        moc: MocClass = cycle.mocs[0] if cycle.mocs else None
        if not moc or moc.moc_status == MocStatus.INCOMPLETE:
            cycle.cycle_status = CycleStatus.ACTIVE
        elif moc.moc_status == MocStatus.PUNCTUAL:
            cycle.cycle_status = CycleStatus.PUNCTUAL
        elif moc.moc_status == MocStatus.DELAYED:
            cycle.cycle_status = CycleStatus.DELAYED
        elif moc.moc_status == MocStatus.DANGEROUSLY_DELAYED:
            cycle.cycle_status = CycleStatus.DANGEROUSLY_DELAYED
        
        CycleRepository.commit_cycle(db)


