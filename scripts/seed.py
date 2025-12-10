from app.db.database import SessionLocal, engine, Base
from app.repositories.user_repository import UserRepository
from app.core.security import hash_password
import app.db.models.user  # ensure model imported

def run():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        repo = UserRepository(db)
        if not repo.get_by_email("admin@example.com"):
            repo.create(name="admin", email="admin@example.com", hashed_password=hash_password("adminpass"))
            print("Created admin user: admin@example.com / adminpass")
        else:
            print("Admin user already exists.")
    finally:
        db.close()

if __name__ == "__main__":
    run()
