from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from src.service.moc import MocService
from src.repository.moc import MocRepository
from src.exceptions import CustomException
from src.model.enum import ProcessStatus
from src.model.licensure import LicensureClass
from src.model.moc import MocClass


class LicensureService:

    @staticmethod
    def complete_licensure_requirements(
        payload,
        db: Session,
    ):
        moc_id = payload.moc_id
        upload_license = payload.upload_license
        upload_moc = payload.upload_moc
        upload_marksheet = payload.upload_marksheet

        moc = MocRepository.get_moc_by_id(moc_id, db)
        if not moc:
            raise CustomException.NotFoundError("MOC")

        current_licensure = moc.licensure
        if not current_licensure:
            raise CustomException.NotFoundError("Licensure record for MOC")

        if upload_license is not None:
            current_licensure.upload_license = upload_license
        if upload_moc is not None:
            current_licensure.upload_moc = upload_moc
        if upload_marksheet is not None:
            current_licensure.upload_marksheet = upload_marksheet

        all_done = current_licensure.upload_license and current_licensure.upload_moc and current_licensure.upload_marksheet
        current_licensure.licensure_status = ProcessStatus.COMPLETED if all_done else ProcessStatus.INCOMPLETE

        MocRepository.change_moc_subcomponents_status(current_licensure, db)

        MocService.change_moc_status(moc_id, db)

        return {
            "moc_id": str(moc_id),
            "upload_license": current_licensure.upload_license,
            "upload_moc": current_licensure.upload_moc,
            "upload_marksheet": current_licensure.upload_marksheet,
            "licensure_status": current_licensure.licensure_status.value,
        }
