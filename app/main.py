from fastapi import FastAPI
from app.core.config import settings
from app.db.database import engine, Base
from app.core.logging import setup_logging
from app.api.v1 import auth, books
from app.api.error_handlers import register_exception_handlers  
from app.middlewares.logging_middleware import LoggingMiddleware

# import models so that sqlalchemy creates tables
import app.db.models.user  
import app.db.models.book  

# create DB tables
Base.metadata.create_all(bind=engine)

setup_logging()# set logging level and other things, in logging.basicConfig
app = FastAPI(title=settings.PROJECT_NAME, version=settings.PROJECT_VERSION)

app.add_middleware(LoggingMiddleware)

# include API routers under /api/v1
app.include_router(auth.router, prefix="/api/v1")
app.include_router(books.router, prefix="/api/v1")

try:
    register_exception_handlers(app)
except Exception:
    pass
