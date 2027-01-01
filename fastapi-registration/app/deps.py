"""Reusable dependencies. Endpoints declare what they need; FastAPI builds and injects it."""
from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User
from app.security import decode_access_token

# Annotated[Type, Depends(...)] = "a Session that FastAPI gets by calling get_db".
# Defining it once means every endpoint can just write `db: DbSession`.
DbSession = Annotated[Session, Depends(get_db)]

# Reads "Authorization: Bearer <token>" from the request. tokenUrl tells the /docs page
# where to log in, which adds the 🔒 Authorize button to the interactive docs.
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def get_current_user(token: Annotated[str, Depends(oauth2_scheme)], db: DbSession) -> User:
    # A dependency that itself depends on two other dependencies (a dependency chain).
    credentials_error = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},  # the standard header for a missing/bad bearer token
    )
    email = decode_access_token(token)
    if email is None:
        raise credentials_error
    user = db.scalar(select(User).where(User.email == email))
    if user is None or not user.is_active:
        raise credentials_error
    return user


CurrentUser = Annotated[User, Depends(get_current_user)]
