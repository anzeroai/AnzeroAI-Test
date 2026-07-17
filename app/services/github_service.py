from github import Github
from app.config import GITHUB_TOKEN

github = Github(GITHUB_TOKEN)

def get_repository(owner, repo):

    repository = github.get_repo(f"{owner}/{repo}")

    return {
        "id": repository.id,
        "owner": repository.owner.login,
        "name": repository.name,
        "full_name": repository.full_name,
        "description": repository.description,
        "default_branch": repository.default_branch,
        "private": repository.private
    }