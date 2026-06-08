from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from src.service.moc import MocService
from src.repository.moc import MocRepository
from src.exceptions import CustomException
from src.model.continuous_learning import ContinuousLearningClass
from src.model.enum import ProcessStatus
from src.model.moc import MocClass


class ContinuousLearningService:

    @staticmethod
    def complete_continuous_learning( 
        payload,
        db: Session,
    ):
        moc_id = payload.moc_id 
        upload_proof = payload.upload_proof 
        certification_proof = payload.certification_proof
 
        
        moc = MocRepository.get_moc_by_id(moc_id, db)
        if not moc:
            raise CustomException.NotFoundError("MOC")

        cl: ContinuousLearningClass = moc.continuous_learning
        if not cl:
            raise CustomException.NotFoundError("Continuous Learning record for MOC")

        if upload_proof is not None:
            cl.upload_proof = upload_proof
        if certification_proof is not None:
            cl.certification_proof = certification_proof

        all_done = cl.upload_proof and cl.certification_proof
        cl.cl_status = ProcessStatus.COMPLETED if all_done else ProcessStatus.INCOMPLETE

        MocService.change_moc_status(moc_id, db)

        return {
            "moc_id": str(moc_id),
            "upload_proof": cl.upload_proof,
            "certification_proof": cl.certification_proof,
            "cl_status": cl.cl_status.value,
        }
