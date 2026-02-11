from fastapi import APIRouter
from mysite.post import Post


router = APIRouter(prefix="/posts", tags=["posts"])

# 게시글 객체들을 저장하는 리스트
posts = []
post_id = 0

@router.post("")
def create_post():
    global post_id
    post_id += 1
    
    post = Post(post_id , "제목", "내용")
    
    posts.append(post)
    
    return post # 글 반환

posts.append(Post(1, "조회용 제목", "조회용 내용"))

# 목록
@router.get("")
def read_post():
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
def update_post(id: int):
    for post in posts:
        if post.id == id:
            post.title = "수정된 제목"
            post.content = "수정된 내용"
            return post
    return post

# 삭제
@router.delete("/{id}")
def delete_post(id: int):
    for i, post in enumerate(posts):
        if post.id == id:
            return posts.pop(i)
            
    return "삭제 실패"


    
    

    


