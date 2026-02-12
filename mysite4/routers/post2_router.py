from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from mysite4.services.post2_service import post2_service
from mysite4.schemas.post2 import Post2Create, Post2DetailResponse, Post2ListResponse
from mysite4.dependencies import get_current_user
from mysite4.models.user import User

router = APIRouter(prefix="/posts2", tags=["posts2"])

    # def create_post(self, db: Session, data: Post2Create, current_user: User):

@router.post("", response_model=Post2DetailResponse, status_code=status.HTTP_201_CREATED)
def create_post(
        data: Post2Create,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user),
    ):
    # Depends(get_db)를 통해 요청마다 새로운 세션을 주입받는다.
    return post2_service.create_post(db, data, current_user)

@router.put("/{id}", response_model=Post2DetailResponse)
def update_post(id: int, data: Post2Create, db: Session = Depends(get_db), current_user: User = Depends(get_current_user),  # 본인 확인용
):
    return post2_service.update_post(db, id, data, current_user)

@router.get("", response_model=list[Post2ListResponse])
def read_posts(db: Session = Depends(get_db), current_user: User = Depends(get_current_user),  # 본인 확인용)
):               
    return post2_service.read_posts(db, current_user)

@router.get("/{id}", response_model=Post2DetailResponse)
def read_post(id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user),
              ):
    return post2_service.read_post_by_id(db, id, current_user)




