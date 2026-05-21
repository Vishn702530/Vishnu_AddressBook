from fastapi import FastAPI
from app.database import Base, engine
from app.routers import router as address_router

app = FastAPI(
    title="Address Book API",
    description="""
    A FastAPI-based Address Book API with CRUD operations
    and nearby address search using geographic coordinates.

    Features:
    - Create, update, delete addresses
    - Search nearby addresses using Haversine formula
    - SQLite database integration
    - SQLAlchemy ORM
    - Pydantic validation
    """,    
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

app.include_router(address_router)


@app.get("/")
def root():
    return {"message": "Address Book API Running"}