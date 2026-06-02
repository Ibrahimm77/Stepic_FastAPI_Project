from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import select, String, Boolean
from database import Base

class Book(Base):
    __tablename__ = "books"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String, nullable=False)
    author: Mapped[str] = mapped_column(String, nullable=False)
    year: Mapped[int]
    pages: Mapped[int]
    is_read: Mapped[bool] = mapped_column(Boolean, default=False)


    
