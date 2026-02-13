from fastapi import FastAPI
from fastapi_pagination import add_pagination
from mysite4.routers.auth_router import router as auth_router
from mysite4.routers.user_router import router as user_router
from mysite4.routers.post_router import router as post_router
from mysite4.routers.post2_router import router as post2_router
from mysite4.routers.async_post_router import router as async_post_router
from mysite4.routers.tag_router import router as tag_router
from mysite4.routers.test import router as test_router
from nplusone.router import router as nplusone_router
from mysite4 import models

# DB 연결 설정 부분
from database import engine, Base

# 기존 테이블 지우기 -> drop table 하고 싶을 때
#Base.metadata.drop_all(bind=engine)

Base.metadata.create_all(bind=engine)
 
app = FastAPI()
add_pagination(app)
app.include_router(post_router)
app.include_router(post2_router)
app.include_router(tag_router)
app.include_router(test_router)
app.include_router(nplusone_router)
app.include_router(auth_router)
app.include_router(user_router)
app.include_router(async_post_router)
