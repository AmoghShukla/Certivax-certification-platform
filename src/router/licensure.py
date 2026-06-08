from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from uuid import UUID

from src.schema.moc import LicensureRequest
from src.service.licensure_service import LicensureService
from src.database.Session import get_db

router = APIRouter(prefix='/licensure', tags=['Licensure'])

@router.patch('/complete_licensure_moc')
def complete_licensure_moc(licensure_request : LicensureRequest, db : Session = Depends(get_db)):
    return LicensureService.complete_licensure_requirements(licensure_request, db)