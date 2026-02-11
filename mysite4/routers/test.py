from fastapi import APIRouter
router = APIRouter()

@router.get("/test")
def test():
    return "테스트 매핑"
