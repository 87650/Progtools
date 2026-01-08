import git
import os

def get_git_diff(repo_path: str, commit_hash: str = None) -> str:
    """Gets the git diff of the repository."""
    try:
        repo = git.Repo(repo_path)
        if commit_hash:
            diff = repo.git.diff(commit_hash)
        else:
            # Default to staged changes, or unstaged if no staged
            diff = repo.git.diff('HEAD')
        return diff
    except Exception as e:
        return f"Error getting git diff: {str(e)}"
