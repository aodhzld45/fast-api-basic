from fastapi import HTTPException, status
from fastapi_basic.mysite3.repositories.post_repository import post_repository
from mysite3.schemas.post import Post, PostCreate

class PostService:
    def create_post(self, data: PostCreate):
        if not data.title:
            raise HTTPException(
                status.HTTP_422_UNPROCESSABLE_CONTENT, "title을 입력하세요."
            )
        if not data.content:
            raise HTTPException(
                status.HTTP_422_UNPROCESSABLE_CONTENT, "content를 입력하세요."
            )
            
        new_post = Post(title=data.title, content=data.content)

        return post_repository.save(new_post)
    
    def read_post(self):
        return post_repository.find_all()
    
    def read_post_by_id(self, id: int):
        post = post_repository.findById(id)
        if not post:
            raise HTTPException(status.HTTP_404_NOT_FOUND, "없는 id입니다.")
        return post
    
    
    def detail_post(self, id :int):
        post = post_repository.findById(id)

        if not id:
            raise HTTPException(
                status.HTTP_404_NOT_FOUND, "해당 글의 id를 찾을 수 없습니다."
            )
        return post
    
    
    def update_post(self, id: int, data: PostCreate):
        
        print('======', id, "-----" , data) 
        # 1. id 존재 검증
        self.read_post_by_id(id)
        
        # 2. id 예외처리
        if not data.title:
            raise HTTPException(
                status.HTTP_422_UNPROCESSABLE_CONTENT, "title을 입력하세요."
            )
        if not data.content:
            raise HTTPException(
                status.HTTP_422_UNPROCESSABLE_CONTENT, "content를 입력하세요."
            )
        # 3. 실제 repositoy.modify 호출.
        return post_repository.modify(id, data)
    
    
    def delete_post(self, id: int):
        # 1. id 존재 검증
        self.read_post_by_id(id)
    
        # 2. 실제 repositoy.delete 호출.
        return post_repository.delete(id)
     
post_service = PostService()
        
        
        
        
    
    
    
    
    
    
    
    

        
    
    
            
        

    