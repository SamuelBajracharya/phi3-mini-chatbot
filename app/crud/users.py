from app.models import UsersBase
from app.schemas import UserAddSchema, UserResponseSchema, UserUpdateSchema
from sqlalchemy.orm import Session

def add_user(user_data: UserAddSchema, db: Session):
    new_user = UserAddSchema(**user_data.dict())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def view_user(user_id: int, db: Session):
    return db.query(UsersBase).filter(UsersBase.user_id == user_id).first()

def update_user(user_id: int, updated_data: UserUpdateSchema, db: Session):
    selected_user = db.query(UsersBase).filter(UsersBase.user_id == user_id).first()
    if selected_user:
        if updated_data.username is not None:
            selected_user.username = updated_data.username
        if updated_data.email is not None:
            selected_user.email = updated_data.email
        if updated_data.password is not None:
            selected_user.password = updated_data.password
    
        db.commit()
        db.refresh(selected_user)
    return selected_user

def delete_user(user_id: int, db: Session):
    selected_user = db.query(UsersBase).filter(UsersBase.user_id == user_id).first()
    if selected_user:
        db.delete(selected_user)
        db.commit()
    return selected_user
