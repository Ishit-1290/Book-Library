from sqlalchemy.orm import Session
from app.repositories.book_repository import BookRepository
from app.repositories.user_repository import UserRepository
from app.db.models.book import Book

class BookService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = BookRepository(db)
        self.user_repo = UserRepository(db)

    def create_book(self, owner_id: int, title: str, author: str, description: str | None) -> Book:
        if not self.user_repo.get_by_id(owner_id):
            raise ValueError("Owner user not found")
        return self.repo.create(title=title, author=author, description=description, owner_id=owner_id)

    def get_book(self, book_id: int) -> Book | None:
        return self.repo.get(book_id)

    def list_books(self, skip: int = 0, limit: int = 100):
        return self.repo.list(skip=skip, limit=limit)

    def update_book(self, book_id: int, current_user_id: int, **kwargs) -> Book:
        book = self.repo.get(book_id)
        if not book:
            raise ValueError("Book not found")
        if book.owner_id != current_user_id:
            raise PermissionError("Not the owner")
        return self.repo.update(book, **kwargs)

    def delete_book(self, book_id: int, current_user_id: int):
        book = self.repo.get(book_id)
        if not book:
            raise ValueError("Book not found")
        if book.owner_id != current_user_id:
            raise PermissionError("Not the owner")
        self.repo.delete(book)
