from fastapi import APIRouter, Depends
from src.model.enum import Cyc
from src.schema import CycleResponse, CycleRequest
from sqlalchemy.orm import Session
from uuid import UUID

from src.service.cycle import CycleService
from src.database.Session import get_db


router = APIRouter(prefix='/cycle', tags=['Cycle'])

@router.post('/create_cycle', response_model=CycleResponse)
def create_cycle(payload : CycleRequest, db : Session = Depends(get_db)):
    return CycleService.create_cycle(payload, db)

@router.post('/get_cycle_by_id', response_model=CycleResponse)
def get_cycle_by_id(cycle_id : UUID, db : Session = Depends(get_db)):
    return CycleService.get_cycle_by_id(cycle_id, db)

@router.post('/get_cycle_by_user_id', response_model=CycleResponse)
def get_cycle_by_user_id(user_id : UUID, db : Session = Depends(get_db)):
    return CycleService.get_cycle_by_user_id(user_id, db)