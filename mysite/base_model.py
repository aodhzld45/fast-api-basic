from pydantic import BaseModel

class Product(BaseModel):
    name: str
    # 기본값 0 설정
    price: int = 0
    # None 허용 및 기본값 None 설정
    description: str | None = None

# 필수 필드인 name만 입력하여 생성
p1 = Product(name="노트북", price=10000, description="노트북의 설명")
print(p1.price) # 0 출력
print(p1.description) # None 출력