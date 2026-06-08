from src.repository.cycle import CycleRepository
from src.schema import CycleResponse, CycleRequest
from src.exceptions import CustomException
from src.model import CycleClass
from uuid import UUID

from sqlalchemy.orm import Session
from datetime import datetime, timezone
from fastapi import status
from fastapi.responses import JSONResponse

class CycleService:

    @staticmethod
    def create_cycle(payload : CycleRequest, db : Session):
        return CycleRepository.create_cycle(payload, db)
    
    @staticmethod
    def get_cycle_by_id(cycle_id : UUID, db : Session):
        return CycleRepository.get_cycle_by_id(cycle_id, db)
    
    @staticmethod
    def get_cycle_by_user_id(user_id : UUID, db : Session):
        return CycleRepository.get_cycle_by_user_id(user_id, db)
        