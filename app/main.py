from fastapi import FastAPI
from app.routers.pull_request_router import router as pull_request_router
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
app.include_router(
    pull_request_router,
    prefix="/pull-requests",
    tags=["Pull Requests"]
)

@app.get("/")
def home():
    return {"message": "Running"}