from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from . import models, database

# Create the tables in the database (if they don't exist)
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI()

# Dependency to get a DB session
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def root():
    return {"message": "Hello, World!"}