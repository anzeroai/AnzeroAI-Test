from pydantic import BaseModel
from datetime import datetime

class RepositoryRequest(BaseModel):
    owner: str
    repo: str
class PullRequestResponse(BaseModel):
    id: int
    github_pr_id: int
    repository_id: int
    number: int
    title: str
    state: str
    author: str
    created_at: datetime
    updated_at: datetime
    merged: bool
    url: str

    class Config:
        from_attributes = True