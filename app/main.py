from fastapi import FastAPI
from app.routers.pull_request_router import router as pull_request_router
from app.database import Base, engine
import app.models
from app.routers.changed_file_router import router as changed_file_router
from app.routers.github_router import router
from app.routers.commit_router import router as commit_router
from app.routers.security_evidence_router import router as security_evidence_router
from app.routers.analysis_router import router as analysis_router
from app.routers.analysis_job_router import (
    router as analysis_job_router
)


app = FastAPI()

app.include_router(
    analysis_job_router,
    prefix="/analysis-jobs",
    tags=["Analysis Jobs"]
)

app.include_router(
    analysis_router,
    prefix="/analysis",
    tags=["Analysis"]
)

# Create database tables
Base.metadata.create_all(bind=engine)

app.include_router(
    security_evidence_router,
    prefix="/security-evidence",
    tags=["Security Evidence"]
)

app.include_router(
    changed_file_router,
    prefix="/changed-files",
    tags=["Changed Files"]
)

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
app.include_router(
    commit_router,
    prefix="/commits",
    tags=["Commits"]
)

@app.get("/")
def home():
    return {"message": "Running"}