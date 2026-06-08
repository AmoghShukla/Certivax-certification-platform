from fastapi import APIRouter, Depends
from src.schema.moc import ContinuousLearningRequest
from src.service.continuous_learning_service import ContinuousLearningService
from src.schema import CycleResponse, CycleRequest
from sqlalchemy.orm import Session
from uuid import UUID

from src.service.cycle import CycleService
from src.database.Session import get_db

router = APIRouter(prefix='/continuous_learning', tags=['Continuous Learning'])

@router.patch('/complete_licensure_moc')
def complete_licensure_moc(cl_request : ContinuousLearningRequest, db : Session = Depends(get_db)):
    return ContinuousLearningService.complete_continuous_learning(cl_request, db)