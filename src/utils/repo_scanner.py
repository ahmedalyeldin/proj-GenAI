from pathlib import Path
import subprocess
from typing import List


def _get_repos_base_dir() -> Path:
    """
    Resolve the base directory where repositories are stored:
    project_root/data/repos
    """
    current_file = Path(__file__).resolve()
    project_root = current_file.parents[2]  # src/utils -> src -> project_root
    repos_dir = project_root / "data" / "repos"
    repos_dir.mkdir(parents=True, exist_ok=True)
    return repos_dir


def clone_repo(repo_url: str) -> Path:
    """
    Clone a Git repository if it does not already exist.

    Args:
        repo_url (str): Git repository URL

    Returns:
        Path: Path to the local cloned repository
    """
    repos_base_dir = _get_repos_base_dir()

    repo_name = repo_url.rstrip("/").split("/")[-1]
    if repo_name.endswith(".git"):
        repo_name = repo_name[:-4]

    repo_path = repos_base_dir / repo_name

    if repo_path.exists():
        print(f"[repo_scanner] Repo already cloned: {repo_path}")
        return repo_path

    result = subprocess.run(
        ["git", "clone", repo_url, str(repo_path)],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        raise RuntimeError(f"Failed to clone repo: {result.stderr}")

    print(f"[repo_scanner] Repo cloned successfully: {repo_path}")
    return repo_path


def scan_repo_files(
    repo_path: Path,
    ignore_dirs: list[str] | None = None
) -> list[Path]:
    """
    Scan a repository and return a list of repo-relative file paths.

    Args:
        repo_path (Path): Path to the cloned repository
        ignore_dirs (list[str], optional): Directory names to ignore

    Returns:
        list[Path]: List of file paths relative to repo root
    """
    if not repo_path.exists():
        raise FileNotFoundError(f"Repository path does not exist: {repo_path}")

    if ignore_dirs is None:
        ignore_dirs = [".git", "__pycache__", "node_modules", ".venv"]

    files: list[Path] = []

    for path in repo_path.rglob("*"):
        if path.is_file() and not any(part in ignore_dirs for part in path.parts):
            # Convert to repo-relative path
            relative_path = path.relative_to(repo_path)
            files.append(relative_path)

    return files

