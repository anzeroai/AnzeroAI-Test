from fastapi import APIRouter
from app.schemas import RepositoryRequest
from app.services.github_service import get_repository

router = APIRouter()

@router.post("/connect")
def connect_repository(request: RepositoryRequest):

    repo = get_repository(
        request.owner,
        request.repo
    )

    return repo