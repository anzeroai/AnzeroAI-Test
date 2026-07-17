from fastapi import FastAPI

from app.database import Base, engine
from app import models
from app.routers.github_router import router

app = FastAPI()

# Create database tables
Base.metadata.create_all(bind=engine)

app.include_router(
    router,
    prefix="/repositories",
    tags=["Repositories"]
)

@app.get("/")
def home():
    return {"message": "Running"}