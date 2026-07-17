from pydantic import BaseModel

class RepositoryRequest(BaseModel):
    owner: str
    repo: str