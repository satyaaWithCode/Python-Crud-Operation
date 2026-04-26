from app.repositories import book_repo

def create_book_service(db, book):
    return book_repo.create_book(db, book)

def get_books_service(db):
    return book_repo.get_all_books(db)

def get_book_service(db, book_id):
    book = book_repo.get_book_by_id(db, book_id)
    if not book:
        raise Exception("Book not found")
    return book

def update_book_service(db, book_id, data):
    book = book_repo.update_book(db, book_id, data)
    if not book:
        raise Exception("Book not found")
    return book

def delete_book_service(db, book_id):
    book = book_repo.delete_book(db, book_id)
    if not book:
        raise Exception("Book not found")
    return book