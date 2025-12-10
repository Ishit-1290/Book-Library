from typing import Generator
from app.db.database import get_db

def get_db_dep() -> Generator:
    yield from get_db()
