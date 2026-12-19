
from pathlib import Path

folder = Path(__file__).resolve().parent / "test_folder"

file_path = folder / "file1.txt"

file_path.write_text("Hello World!", encoding="utf-8")

print("file1.txt modified successfully!")
print("New content: Hello World!")
