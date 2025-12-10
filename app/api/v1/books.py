from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.api.deps import get_db_dep
from app.schemas.book import BookCreate, BookResponse, BookUpdate
from app.services.book_service import BookService
from app.api.v1.auth_utils import get_current_user

router = APIRouter(prefix="/books", tags=["books"])

@router.get("/", response_model=List[BookResponse])
def list_books(skip: int = 0, limit: int = 100, db: Session = Depends(get_db_dep)):
    svc = BookService(db)
    return svc.list_books(skip=skip, limit=limit)

@router.get("/{book_id}", response_model=BookResponse)
def get_book(book_id: int, db: Session = Depends(get_db_dep)):
    svc = BookService(db)
    book = svc.get_book(book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@router.post("/", response_model=BookResponse, status_code=201)
def create_book(payload: BookCreate, current_user=Depends(get_current_user), db: Session = Depends(get_db_dep)):
    svc = BookService(db)
    return svc.create_book(owner_id=current_user.id, title=payload.title, author=payload.author, description=payload.description)

@router.put("/{book_id}", response_model=BookResponse)
def update_book(book_id: int, payload: BookUpdate, current_user=Depends(get_current_user), db: Session = Depends(get_db_dep)):
    svc = BookService(db)
    try:
        book = svc.update_book(book_id=book_id, current_user_id=current_user.id, title=payload.title, author=payload.author, description=payload.description)
    except ValueError:
        raise HTTPException(status_code=404, detail="Book not found")
    except PermissionError:
        raise HTTPException(status_code=403, detail="Not authorized to update this book")
    return book

@router.delete("/{book_id}", status_code=204)
def delete_book(book_id: int, current_user=Depends(get_current_user), db: Session = Depends(get_db_dep)):
    svc = BookService(db)
    try:
        svc.delete_book(book_id=book_id, current_user_id=current_user.id)
    except ValueError:
        raise HTTPException(status_code=404, detail="Book not found")
    except PermissionError:
        raise HTTPException(status_code=403, detail="Not authorized to delete this book")
    return None
