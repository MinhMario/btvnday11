from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from database import get_db
from schemas import BookCreateSchema, BookUpdateSchema, BookResponseSchema
from service import services as book_service

router = APIRouter(prefix="/api/v1/books", tags=["Books"])


@router.get("/search", response_model=list[BookResponseSchema])
def search_books(query: str, db: Session = Depends(get_db)):
    return book_service.search_books(db, query)


@router.get("/borrow-warning", response_model=list[BookResponseSchema])
def borrow_warning(threshold: int = 5, db: Session = Depends(get_db)):
    return book_service.get_borrow_warning(db, threshold)


@router.get("/top-borrowed", response_model=list[BookResponseSchema])
def top_borrowed(limit: int = 5, db: Session = Depends(get_db)):
    return book_service.get_top_borrowed(db, limit)



@router.post("", status_code=status.HTTP_201_CREATED, response_model=BookResponseSchema)
def create_book(book: BookCreateSchema, db: Session = Depends(get_db)):
    return book_service.create_book(db, book)


@router.get("", response_model=list[BookResponseSchema])
def get_all_books(db: Session = Depends(get_db)):
    return book_service.get_all_books(db)


@router.get("/{id}", response_model=BookResponseSchema)
def get_book_by_id(id: int, db: Session = Depends(get_db)):
    return book_service.get_book_by_id(db, id)


@router.put("/{id}", response_model=BookResponseSchema)
def update_book(id: int, book: BookUpdateSchema, db: Session = Depends(get_db)):
    return book_service.update_book(db, id, book)


@router.delete("/{id}")
def delete_book(id: int, db: Session = Depends(get_db)):
    return book_service.delete_book(db, id)