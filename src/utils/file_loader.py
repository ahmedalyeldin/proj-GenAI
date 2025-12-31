from pathlib import Path


def load_file(file_path: Path) -> str | None:
    """
    Load a file generically.

    Args:
        file_path (Path): Absolute or relative path to a file

    Returns:
        str | None: File content as text, or None if unreadable
    """
    if not file_path.exists() or not file_path.is_file():
        raise FileNotFoundError(f"File not found: {file_path}")

    try:
        return file_path.read_text(encoding="utf-8", errors="replace")
    except Exception:
        return None
