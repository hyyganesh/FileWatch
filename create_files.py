
from pathlib import Path

# Locate the test_folder beside this script
folder = Path(__file__).resolve().parent / "test_folder"

# Create folder if it doesn't exist
folder.mkdir(exist_ok=True)

# Sample files and their contents
files = {
    "file1.txt": "Hello World",
    "file2.txt": "Cybersecurity",
    "file3.txt": "File Integrity",
    "file4.txt": "Python Programming",
    "file5.txt": "SkillMe Internship"
}

# Create all five text files
for filename, content in files.items():
    file_path = folder / filename
    file_path.write_text(content, encoding="utf-8")
    print(f"Created: {filename}")

print("\nAll five sample files created successfully!")
