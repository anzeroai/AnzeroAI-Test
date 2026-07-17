from github import Github
from github.GithubException import UnknownObjectException, BadCredentialsException

from fastapi import HTTPException, status

from app.config import GITHUB_TOKEN

github = Github(GITHUB_TOKEN)


def get_repository(owner: str, repo: str):

    try:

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

    except UnknownObjectException:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Repository not found on GitHub."
        )

    except BadCredentialsException:

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid GitHub credentials."
        )

    except Exception as e:

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )