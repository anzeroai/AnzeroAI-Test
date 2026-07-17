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
def get_pull_requests(owner: str, repo: str):

    repository = github.get_repo(f"{owner}/{repo}")

    pull_requests = repository.get_pulls(
        state="all"
    )

    result = []

    for pr in pull_requests:

        result.append({

            "github_pr_id": pr.id,

            "number": pr.number,

            "title": pr.title,

            "state": pr.state,

            "author": pr.user.login,

            "created_at": pr.created_at,

            "updated_at": pr.updated_at,

            "merged": pr.is_merged(),

            "url": pr.html_url

        })

    return result