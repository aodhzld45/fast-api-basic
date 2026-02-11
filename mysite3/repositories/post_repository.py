from mysite3.schemas.post import Post, PostCreate

class PostRepository:
    def __init__(self):
        self.posts = []
        self.post_id = 0
        
    def save(self, create_post: Post):
        self.post_id += 1
        create_post.id = self.post_id
        self.posts.append(create_post)
        return create_post
    
    def find_all(self):
        return self.posts

    def findById(self, id :int):
        for post in self.posts:
            if post.id == id:
                return post
                        
    def modify(self, id: int, data: PostCreate):
        for post in self.posts:
            if post.id == id:
                post.title = data.title
                post.content = data.content
                return post
        return None       
    
    def delete(self, id: int):
        for i, post in enumerate(self.posts):
            if post.id == id:
                return self.posts.pop(i)
    
    
post_repository = PostRepository()

# post_repository.save(Post("제목1", "내용1"))
# post_repository.save(Post("제목2", "내용2"))
# post_repository.save(Post("바뀔제목", "바뀔내용"))
# post_repository.save(Post("검색될제목", "ㅇㅁㄴ"))

        
    

        
