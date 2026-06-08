from datetime import datetime, timezone
from uuid import UUID
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import select
from sqlalchemy.orm import Session

from src.exceptions import CustomException
from src.model import UserRoleClass

class UserRoleRepository:

    @staticmethod
    def register_role(payload, db):
        try:
            if not isinstance(payload, UserRoleClass):
                new_payload = UserRoleClass(
                    user_id = payload.user_id,
                    user_role = payload.user_role,
                    updated_at = datetime.now(timezone.utc)
                )
            else:
                new_payload=payload
            db.add(new_payload)
            db.commit()
            db.refresh(new_payload)
            return new_payload
        except SQLAlchemyError as e:
            db.rollback()
            raise CustomException.RepositoryError(f"Error while Registering Role for user_id : {payload.user_id}")
    
    @staticmethod
    def temporary_register_role(payload, db):
        try:
            db.add(payload)
            db.flush()
        except SQLAlchemyError as e:
            raise CustomException.RepositoryError("Error while Stagig the Updates")

    @staticmethod
    def get_user_role_by_user_id_single(user_id, db):
        try:
            return db.execute(
                select(UserRoleClass)
                .where(
                    UserRoleClass.user_id==user_id,
                    UserRoleClass.is_deleted==False
                )
            ).scalars().first()
        except SQLAlchemyError as e:
            raise CustomException.UserNotFoundError()
    
    @staticmethod
    def get_user_roles_by_user_id(user_id, db):
        try:
            return db.execute(
                select(UserRoleClass)
                .where(
                    UserRoleClass.user_id==user_id,
                    UserRoleClass.is_deleted==False
                )
            ).scalars().all()
        except SQLAlchemyError as e:
            raise CustomException.UserNotFoundError()
        
    def get_user_by_role(query, db):
        try:
            return db.execute(query).scalars().all()
        except SQLAlchemyError as e:
            raise CustomException.UserRoleNotFoundError()
    
    def get_userrole_by_user_id_and_role(user_id : UUID, user_role, db : Session):
        return db.execute(
            select(UserRoleClass)
            .where(
                UserRoleClass.user_id==user_id,
                UserRoleClass.user_role==user_role,
                UserRoleClass.is_deleted==False
            )
        ).scalars().first()
    
    @staticmethod
    def replace_role(user_id, new_role, db):
        changed_role = UserRoleClass(
            user_id=user_id, 
            user_role=new_role
        )
        db.add(changed_role)
        
    @staticmethod
    def get(query, db):
        return db.execute(query).scalars().all()