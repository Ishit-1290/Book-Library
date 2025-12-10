from sqlalchemy.orm import Session
from app.db.models.book import Book

class BookRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, title: str, author: str, description: str | None, owner_id: int) -> Book:
        book = Book(title=title, author=author, description=description, owner_id=owner_id)
        self.db.add(book)
        self.db.commit()
        self.db.refresh(book)
        return book

    def get(self, book_id: int) -> Book | None:
        return self.db.query(Book).filter(Book.id == book_id).first()

    def list(self, skip: int = 0, limit: int = 100):
        return self.db.query(Book).offset(skip).limit(limit).all()

    def update(self, book: Book, **kwargs) -> Book:
        for k, v in kwargs.items():
            if v is not None and hasattr(book, k):
                setattr(book, k, v)
        self.db.add(book)
        self.db.commit()
        self.db.refresh(book)
        return book

    def delete(self, book: Book):
        self.db.delete(book)
        self.db.commit()
