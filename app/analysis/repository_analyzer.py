from sqlalchemy.orm import Session

from app.services.repository_service import (
    get_repository_by_id
)

from app.analysis.sync_engine import (
    synchronize_repository
)

from app.analysis.analysis_engine import (
    analyze_changed_file
)
def analyze_repository(
    db: Session,
    repository_id: int
):

    # Load repository
    repository = get_repository_by_id(
        db,
        repository_id
    )
    total_findings = 0

    for changed_file in result["changed_files"]:

        total_findings += analyze_changed_file(
            db,
            changed_file
        )



    if repository is None:
        raise Exception("Repository not found.")

    # Sync Pull Requests
    sync_pull_requests(
        db,
        repository
    )

    # Load repository pull requests
    pull_requests = [
        pr
        for pr in get_all_pull_requests(db)
        if pr.repository_id == repository.id
    ]

    # Sync Commits
    for pr in pull_requests:
        sync_commits(
            db,
            pr
        )

    # Load repository commits
    commits = [
        commit
        for commit in get_all_commits(db)
        if commit.pull_request.repository_id == repository.id
    ]

    # Sync Changed Files
    for commit in commits:
        sync_changed_files(
            db,
            commit
        )

    # Load repository changed files
    changed_files = [
        file
        for file in get_all_changed_files(db)
        if file.commit.pull_request.repository_id == repository.id
    ]

    # Return summary
    return {

    "repository": repository.full_name,

    "pull_requests": len(
        result["pull_requests"]
    ),

    "commits": len(
        result["commits"]
    ),

    "changed_files": len(
        result["changed_files"]
    ),

    "findings": len(
        findings
    ),

    "status": "Analysis completed."

    }