# models/post.py 수정

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.ext.associationproxy import association_proxy, AssociationProxy
from sqlalchemy import String, Text
from database import Base
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .comment import Comment
    from .post_tag import PostTag
    from .tag import Tag

class Post(Base):
    __tablename__ = "posts"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(50), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    
    post_tags: Mapped[list["PostTag"]] = relationship(
        back_populates="post", cascade="all, delete-orphan"
    )
    
    # 논리적 지름길: post.tags 로 Tag 객체들에 바로 접근
    tags: AssociationProxy[list["Tag"]] = association_proxy(
        "post_tags", 
        "tag",
        creator=lambda tag_obj: PostTag(tag=tag_obj) # PostTag 객체를 생성하는 법을 알려줌
    )    
    
    comments: Mapped[list["Comment"]] = relationship("Comment", back_populates="post", cascade="all, delete-orphan")
    