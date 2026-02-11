from pydantic import ValidationError, BaseModel

class Post:
    def __init__(self, id, title, content):
        self.id = id
        self.title = title
        self.content = content
            
            
class User(BaseModel):
    id: int
    name: str
    height: float
    
    
try:
    # height 필드에 정수로 변환 불가능한 문자열 입력
    invalid_data = {"id": "123", "name": "이름", "height": "키"}
    invalid_user = User(**invalid_data)
    print(invalid_user)
except ValidationError as e:
    # 오류 내용 출력
    print(e.json())
    # 데이터 형식이 일치하지 않음을 알리는 로그 확인 가능