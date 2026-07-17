from sqlalchemy.orm import Session

from app.services.pull_request_service import (
    sync_pull_requests,
    get_all_pull_requests
)

from app.services.commit_service import (
    sync_commits,
    get_all_commits
)

from app.services.changed_file_service import (
    sync_changed_files,
    get_all_changed_files
)


def synchronize_repository(
    db: Session,
    repository
):

    # Pull Requests
    sync_pull_requests(
        db,
        repository
    )

    pull_requests = [
        pr
        for pr in get_all_pull_requests(db)
        if pr.repository_id == repository.id
    ]

    # Commits
    for pr in pull_requests:
        sync_commits(
            db,
            pr
        )

    commits = [
        commit
        for commit in get_all_commits(db)
        if commit.pull_request.repository_id == repository.id
    ]

    # Changed Files
    for commit in commits:
        sync_changed_files(
            db,
            commit
        )

    changed_files = [
        file
        for file in get_all_changed_files(db)
        if file.commit.pull_request.repository_id == repository.id
    ]

    return {

        "pull_requests": pull_requests,

        "commits": commits,

        "changed_files": changed_files

    }