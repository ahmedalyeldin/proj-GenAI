from utils.repo_scanner import clone_repo, scan_repo_files
from pathlib import Path
from utils.file_loader import load_file
from utils.json_writer import write_json

repo_path = clone_repo("https://github.com/AsyncFuncAI/deepwiki-open.git")
files = scan_repo_files(repo_path)

#for f in files:
#    print(str(f))


files_as_strings = [str(f) for f in files]

# Save JSON
write_json(files_as_strings)

content = load_file(Path("/Users/ahmedalyeldin/Documents/code_wiki/data/artifacts/structure/repo_files.json"))
print(content)