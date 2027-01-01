"""User routes that need a logged-in user."""
from fastapi import APIRouter

from app.deps import CurrentUser
from app.models import User
from app.schemas import UserOut

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me", response_model=UserOut)
def read_me(current_user: CurrentUser) -> User:
    # Just declaring `current_user: CurrentUser` protects this route: FastAPI runs
    # get_current_user first, and if the token is missing or invalid the endpoint never runs (401).
    return current_user
