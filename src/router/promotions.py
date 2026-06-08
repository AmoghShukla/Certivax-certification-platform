from fastapi import APIRouter, Depends
from pydantic import EmailStr
from sqlalchemy.orm import Session

from src.service.promotions import PromotionsService
from src.database.Session import get_db
from src.schema.auth import LoginResponse, LoginUser, RegisterUser
from src.schema.user import UserResponse
from src.service.auth import AuthService


router = APIRouter(prefix='/promotions', tags=['Promotions'])

@router.post('/register', response_model=UserResponse)
def make_admin(email_id : EmailStr, db : Session = Depends(get_db)):
    return PromotionsService.promote_to_admin(email_id, db)
