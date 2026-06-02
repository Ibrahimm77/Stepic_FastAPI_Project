from sqlalchemy import select, update, delete, insert
from sqlalchemy.ext.asyncio import AsyncSession
from models.books import Book  
from schemas.books import SBookAdd, SBook

class BookRepository:
    
    @classmethod
    async def add_book(cls, session: AsyncSession, book_data: SBookAdd):
        # Тут будет ваш асинхронный код для insert
        new_book = Book(**book_data.model_dump())
        session.add(new_book)
        await session.commit()
        await session.refresh(new_book)
        return new_book

    @classmethod
    async def get_all_books(cls, session: AsyncSession):
        # Тут будет ваш асинхронный код для select всех книг
        stmt = select(Book)
        result = await session.execute(stmt)
        return result.scalars().all()

    @classmethod
    async def get_book_by_id(cls, session: AsyncSession, book_id: int):
        # Тут будет ваш асинхронный код для поиска одной книги
        stmt = select(Book).where(Book.id==book_id)
        result = await session.execute(stmt)
        return result.scalar_one_or_none()

    @classmethod
    async def update_book(cls, session: AsyncSession, book_id: int, book_data: SBookAdd):
        # Тут будет ваш асинхронный код для update
        stmt = (
            update(Book)
            .filter_by(id=book_id)
            .values(**book_data.model_dump())
            .returning(Book)
        )
        result = await session.execute(stmt)
        await session.commit()
        return result.scalar_one_or_none()

    
    @classmethod
    async def delete_book(cls, session: AsyncSession, book_id: int):
        # 1. Проверяем, существует ли книга в базе
        book = await session.get(Book, book_id)
        if not book:
            return False  # Сигнал для роутера: книги не было, нужно вернуть 404
            
        # 2. Если книга найдена, удаляем её
        await session.delete(book)
        await session.commit()
        return True  # Сигнал для роутера: всё прошло успешно, нужно вернуть 204
