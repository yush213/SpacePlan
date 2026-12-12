"""SpacePlan backend (FastAPI).

Run from the backend folder with:
    uvicorn app.main:app --reload
Then open http://localhost:8000/docs to see and try every endpoint.
"""
from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import inspect, text
from sqlalchemy.orm import Session

from . import models  # noqa: F401  (importing registers all 11 tables)
from .database import Base, engine, get_db

# The React dev server runs on port 5173. Only these addresses may call the API.
FRONTEND_ORIGINS = ["http://localhost:5173", "http://127.0.0.1:5173"]


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Creates any missing tables when the server starts (fine for development).
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="SpacePlan API", version="0.1.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=FRONTEND_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health(db: Session = Depends(get_db)):
    """Simple check that the server and the database are working."""
    db.execute(text("SELECT 1"))
    tables = inspect(engine).get_table_names()
    return {"status": "ok", "database": "connected", "tables": len(tables)}


# Real endpoints from the Week 2 API list will go under /api/v1, for example:
#   POST /api/v1/rooms, PUT /api/v1/rooms/{id}/preferences, POST /api/v1/layouts/validate
