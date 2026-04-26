from fastapi import APIRouter, Depends # Used to create routes. router = APIRouter() - it store endpoints , deppends -Dependency Injection
from sqlalchemy.orm import Session # used for db connection obj 
from app.db.session import SessionLocal # Creates DB session.
from app.schemas.book_schema import BookCreate, BookResponse
from app.services import book_service

router = APIRouter(prefix="/books", tags=["Books"])

# DB dependency
def get_db():
    db = SessionLocal()  # used for create db connection
    try:
        yield db
    finally:
        db.close()

# ➕ Create
@router.post("/", response_model=BookResponse)
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    return book_service.create_book_service(db, book)

# 📖 Get all
@router.get("/", response_model=list[BookResponse])
def get_books(db: Session = Depends(get_db)):
    return book_service.get_books_service(db)

# 🔍 Get by ID
@router.get("/{book_id}", response_model=BookResponse)
def get_book(book_id: int, db: Session = Depends(get_db)):
    return book_service.get_book_service(db, book_id)

# ✏️ Update
@router.put("/{book_id}", response_model=BookResponse)
def update_book(book_id: int, book: BookCreate, db: Session = Depends(get_db)):
    return book_service.update_book_service(db, book_id, book)

# ❌ Delete
@router.delete("/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    return book_service.delete_book_service(db, book_id)