# Book Library API

FastAPI + SQLAlchemy + JWT example — book library REST API.

## Features
- FastAPI endpoints for books and users
- SQLAlchemy ORM + Alembic migrations
- JWT authentication (python-jose)
- Docker + docker-compose for local development
- GitHub Actions CI example (lint + tests)

## Quickstart (local)
1. Copy `.env.example` → `.env` and update values.
2. Create virtualenv and install:
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
