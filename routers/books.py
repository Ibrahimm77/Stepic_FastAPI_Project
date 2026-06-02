from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from database import SessionDep
from repository import BookRepository
from schemas.books import SBook, SBookAdd

router = APIRouter(prefix="/books", tags=["Books"])



@router.get("", response_model=list[SBook], status_code=status.HTTP_200_OK)
async def get_all_books(db: SessionDep): # Просто пишем наш новый тип!

    # Вызывает метод из репозитория, передавая туда сессию db
    books = await BookRepository.get_all_books(session=db)
    return books




@router.post("", response_model=SBook, status_code=status.HTTP_201_CREATED)
async def create_book(db: SessionDep, client_json: SBookAdd):

    book = await BookRepository.add_book(session=db, book_data=client_json)
    return book
    
@router.get("/{book_id}", response_model=SBook)
async def get_id_book(db: SessionDep, book_id: int):
    book = await BookRepository.get_book_by_id(session=db, book_id=book_id)
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Книга не найдена")
    return book

@router.put("/{book_id}", response_model=SBook, status_code=status.HTTP_200_OK)
async def update_book(db: SessionDep, book_id: int, client_json: SBookAdd):
    book = await BookRepository.update_book(session=db, book_id=book_id, book_data=client_json)
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Книга не найдена")

    return  book

@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(db: SessionDep, book_id: int):
    book = await BookRepository.delete_book(session=db, book_id=book_id)

    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Книга не найдена")
    
    return None