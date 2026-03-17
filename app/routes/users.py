from fastapi import APIRouter, Depends
from sqlmodel import Session, select

from app.database import get_session
from app.models.user import User
from app.schemas.user import UserCreate, UserRead

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("/", response_model=UserRead)
def create_user(user_data: UserCreate, session: Session = Depends(get_session)):
    user = User(
        username=user_data.username,
        email=user_data.email,
        hashed_password=user_data.password  # vi fixar hashing sen
    )

    session.add(user)
    session.commit()
    session.refresh(user)

    return user


@router.get("/", response_model=list[UserRead])
def get_users(session: Session = Depends(get_session)):
    users = session.exec(select(User)).all()
    return users