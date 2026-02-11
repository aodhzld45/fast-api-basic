from fastapi import APIRouter
from mysite2.post import PostCreate, Post

router = APIRouter(prefix="/posts-pydantic", tags=["posts-pydantic"])

posts = []
post_id = 0

@router.post("")
def create_posts(post_data: PostCreate):
    global post_id
    post_id += 1
    
    post_data= Post(post_id, post_data.title, post_data.content)
    posts.append(post_data)
    
    return post_data

@router.get("")
def read_posts():
    return posts

# 상세.
@router.get("/{id}")
def detail_post(id: int):
    for post in posts:
        if post.id == id:
            return post
    return None

# 수정
@router.put("/{id}")
def update_post(id: int, update_data: PostCreate):
    for post in posts:
        if post.id == id:
            post.title = update_data.title
            post.content = update_data.content
            return post
    return "수정 실패"

# 삭제
@router.delete("/{id}")
def delete_post(id: int):
    for i, post in enumerate(posts):
        if post.id == id:
            return posts.pop(i)
            
    return "삭제 실패"
    




    
    