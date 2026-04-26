from sqlalchemy.orm import Session #  Session is like DB connection object. #data-save,fetch,update,delete
from app.models.book import Book

def create_book(db: Session, book):
    new_book = Book(**book.dict())
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book

def get_all_books(db: Session):
    return db.query(Book).all()

def get_book_by_id(db: Session, book_id: int):
    return db.query(Book).filter(Book.id == book_id).first()

def update_book(db: Session, book_id: int, data):
    book = get_book_by_id(db, book_id)
    if not book:
        return None

    for key, value in data.dict().items():
        setattr(book, key, value)

    db.commit()
    db.refresh(book)
    return book

def delete_book(db: Session, book_id: int):
    book = get_book_by_id(db, book_id)
    if not book:
        return None

    db.delete(book)
    db.commit()
    return book