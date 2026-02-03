from pathlib import Path

root_path = Path(__file__).resolve().parent
SAMPLE_FILE = root_path/"sample.txt"
def read_file(path: Path = SAMPLE_FILE) -> str:
    return path.read_text(encoding="utf-8")

