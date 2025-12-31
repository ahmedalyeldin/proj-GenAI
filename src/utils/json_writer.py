# src/utils/json_writer.py
import json
from pathlib import Path
from typing import Any, List, Union


def write_json(data: Union[List[Any], Any], file_name: str = "repo_files.json") -> None:
    """
    Write data to a JSON file inside data/artifacts/structure/.
    Automatically converts Path objects to strings.

    Args:
        data (Any or List[Any]): JSON-serializable data or list of Path objects
        file_name (str): Name of the JSON file (default: repo_files.json)
    """
    # Convert Path objects to strings if needed
    if isinstance(data, list):
        data_to_write = [str(d) if isinstance(d, Path) else d for d in data]
    else:
        data_to_write = str(data) if isinstance(data, Path) else data

    # Fixed output path
    project_root = Path(__file__).resolve().parents[2]  # src/utils -> src -> project_root
    output_path = project_root / "data" / "artifacts" / "structure" / file_name
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Write JSON
    with output_path.open("w", encoding="utf-8") as f:
        json.dump(data_to_write, f, indent=2, ensure_ascii=False)

    print(f"[json_writer] JSON saved to {output_path}")
