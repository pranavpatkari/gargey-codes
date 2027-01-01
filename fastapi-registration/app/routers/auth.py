"""Auth routes: register and log in."""
import logging
from typing import Annotated

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app.deps import DbSession
from app.models import User
from app.schemas import Token, UserCreate, UserOut
from app.security import create_access_token, hash_password, verify_password

log = logging.getLogger("app.auth")

# A router groups related endpoints. prefix is added to every path; tags group them in /docs.
router = APIRouter(prefix="/auth", tags=["auth"])


def send_welcome_email(email: str, name: str) -> None:
    # Stand-in for a real email service. It runs AFTER the response is sent (see BackgroundTasks),
    # so a slow mail server never makes the user wait for "registered".
    log.info("Welcome email queued for %s (%s)", email, name)


@router.post("/register", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def register(user_in: UserCreate, db: DbSession, background_tasks: BackgroundTasks) -> User:
    # user_in is already validated by Pydantic. If we get here, the email looks valid,
    # the name is 2-100 characters and the password passed our strength rule.
    email = user_in.email.lower()
    if db.scalar(select(User).where(User.email == email)):
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already registered")

    user = User(email=email, full_name=user_in.full_name, hashed_password=hash_password(user_in.password))
    db.add(user)
    try:
        db.commit()
    except IntegrityError:
        # Two requests registering the same email at the same moment can both pass the check above.
        # The unique constraint in the database catches the second one.
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already registered")
    db.refresh(user)  # reload generated values like id and created_at

    background_tasks.add_task(send_welcome_email, user.email, user.full_name)
    return user  # response_model=UserOut filters this ORM object down to the safe public fields


@router.post("/login", response_model=Token)
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()], db: DbSession) -> Token:
    # OAuth2PasswordRequestForm reads form fields "username" and "password" (the OAuth2 standard),
    # which is what the 🔒 Authorize button in /docs sends. We use the email as the username.
    user = db.scalar(select(User).where(User.email == form.username.lower()))
    if user is None or not verify_password(form.password, user.hashed_password):
        # Same message for "no such user" and "wrong password": do not reveal which emails exist.
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return Token(access_token=create_access_token(user.email))
