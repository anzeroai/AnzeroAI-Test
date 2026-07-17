from fastapi import FastAPI

from app.database import Base, engine

import app.models

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="ANZERO-AI",
    version="0.1.0"
)

@app.get("/")
def home():
    return {"message": "Backend Running"}