from github import Github
from app.config import GITHUB_TOKEN

github = Github(GITHUB_TOKEN)

def get_authenticated_user():
    user = github.get_user()

    return {
        "username": user.login,
        "name": user.name,
        "public_repos": user.public_repos
    }