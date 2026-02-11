from mysite4.dependencies import get_current_user
from mysite4.schemas.user import UserResponse
from mysite4.models.user import User 
from fastapi import APIRouter, Depends, status

router = APIRouter(prefix="/test" ,tags=["Login"])

@router.get("/me", response_model=UserResponse)
def get_me(current_user: User = Depends(get_current_user)):
    return current_user