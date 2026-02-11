from fastapi import APIRouter, status
from mysite3.services.post_service import post_service
from mysite3.schemas.post import PostCreate, PostDetailResponse, PostListResponse

router = APIRouter(prefix="/posts-mvc")

@router.get("", response_model=list[PostListResponse])
def read_post_list():
    return post_service.read_post()

@router.get("{id}", response_model=PostDetailResponse)
def detail_post(id: int):
    return post_service.detail_post(id)
    

@router.post("", response_model=PostDetailResponse, status_code=status.HTTP_201_CREATED)
def create_post(data: PostCreate):
    return post_service.create_post(data)

@router.put("/{id}", response_model=PostDetailResponse)
def update_post(id: int, data: PostCreate):    
    return post_service.update_post(id, data)

@router.delete("/{id}")
def delete_post(id: int):
    return post_service.delete_post(id)





