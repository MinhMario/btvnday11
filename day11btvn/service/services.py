from sqlalchemy.orm import Session
from sqlalchemy import or_
from fastapi import HTTPException, status

from models import Book as BookModel
from schemas import BookCreateSchema, BookUpdateSchema


def create_book(db: Session, book: BookCreateSchema):
    new_book = BookModel(**book.model_dump())
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book


def get_all_books(db: Session):
    return db.query(BookModel).all()


def get_book_by_id(db: Session, book_id: int):
    book = db.query(BookModel).filter(BookModel.id == book_id).first()
    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Không tìm thấy sách với id: {book_id}"
        )
    return book


def update_book(db: Session, book_id: int, book: BookUpdateSchema):
    existing_book = get_book_by_id(db, book_id)  

    update_data = book.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(existing_book, key, value)

    db.commit()
    db.refresh(existing_book)
    return existing_book


def delete_book(db: Session, book_id: int):
    existing_book = get_book_by_id(db, book_id)
    db.delete(existing_book)
    db.commit()
    return {"message": f"Đã xoá sách có id: {book_id}"}


def search_books(db: Session, query: str):
    keyword = f"%{query}%"
    return db.query(BookModel).filter(
        or_(
            BookModel.title.ilike(keyword),
            BookModel.author.ilike(keyword),
            BookModel.category.ilike(keyword),
        )
    ).all()


def get_borrow_warning(db: Session, threshold: int = 5):
    return db.query(BookModel).filter(
        BookModel.available_quantity <= threshold
    ).all()


def get_top_borrowed(db: Session, limit: int = 5):
    return db.query(BookModel).order_by(
        BookModel.borrow_count.desc()
    ).limit(limit).all()