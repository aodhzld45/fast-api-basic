from sqlalchemy.orm import Session, joinedload
from sqlalchemy import select
from mysite4.models.post2 import Post2
from mysite4.models.user import User
from mysite4.schemas.post2 import Post2Create

class Post2Repository:
    def save(self, db: Session, new_post: Post2):
        # 세션의 작업 목록에 새로운 객체를 추가한다.
        db.add(new_post)
        return new_post  
    
    def find_all(self, db: Session):
        return db.scalars(
            select(Post2).options(joinedload(Post2.user))
        ).all()

    def find_by_id(self, db: Session, id: int):
        return db.scalars(
            select(Post2).options(joinedload(Post2.user)).where(Post2.id == id)
        ).first()
        
    def find_by_user_id(self, db: Session, user_id: int):
        """특정 유저가 작성한 게시글 목록 조회"""
        return db.scalars(
            select(Post2)
            .options(joinedload(Post2.user))
            .where(Post2.user_id == user_id)
        ).all()
        
    def update(self, db: Session, post2: Post2, data: Post2Create):
        # 이미 조회된 객체의 속성을 변경하면 세션이 이를 감지한다.
        post2.title = data.title
        post2.content = data.content
        return post2

    def delete(self, db: Session, post: Post2):
        # 세션에서 해당 객체를 삭제 대상으로 표시한다.
        db.delete(post)    
        
post2_repository = Post2Repository()
          
        
