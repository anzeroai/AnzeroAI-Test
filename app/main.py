from fastapi import FastAPI
from app.routers.github_router import router

app = FastAPI()

app.include_router(
    router,
    prefix="/repositories",
    tags=["Repositories"]
)

@app.get("/")
def home():
    return {"message": "Running"}
