from pydantic import BaseModel
from uuid import UUID

from src.model.enum import MocStatus

class MocRequest(BaseModel):
    cycle_id : UUID

class MocResponse(BaseModel):
    moc_id : UUID
    cycle_id : UUID
    moc_status : MocStatus

class MocPaymentRequest(BaseModel):
    moc_id: UUID
    portal_payment: bool
    examination_payment: bool 
    certificate_payment: bool 


class LicensureRequest(BaseModel):
    moc_id: UUID
    upload_license: bool 
    upload_moc: bool
    upload_marksheet: bool 


class ContinuousLearningRequest(BaseModel):
    moc_id: UUID
    upload_proof: bool 
    certification_proof: bool 