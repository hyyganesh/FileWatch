
import hashlib
import json
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent
TEST_FOLDER = BASE_DIR / "test_folder"
BASELINE_FILE = BASE_DIR / "baseline.json"


# Calculate SHA-256 hash
def hash_file(path):
    sha = hashlib.sha256()

    with open(path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha.update(chunk)

    return sha.hexdigest()


# Scan folder and create file hash dictionary
def snapshot(folder):
    folder = Path(folder)
    result = {}

    if not folder.exists():
        print("Folder does not exist:", folder)
        return result

    for path in folder.rglob("*"):
        if path.is_file():
            try:
                relative_path = str(path.relative_to(folder))
                result[relative_path] = hash_file(path)

            except OSError as error:
                print("Cannot read file:", path, error)

    return result


# Create and save baseline
def create_baseline(folder, baseline_file):
    data = snapshot(folder)

    with open(baseline_file, "w") as file:
        json.dump(data, file, indent=4)

    print("\nBaseline created successfully!")
    print("Files recorded:", len(data))


# Compare current files with baseline
def check_changes(folder, baseline_file):

    if not baseline_file.exists():
        print("Baseline not found. Create baseline first.")
        return None

    try:
        with open(baseline_file, "r") as file:
            old = json.load(file)

    except (OSError, json.JSONDecodeError) as error:
        print("Cannot load baseline:", error)
        return None

    new = snapshot(folder)

    old_files = set(old.keys())
    new_files = set(new.keys())

    added = sorted(new_files - old_files)
    deleted = sorted(old_files - new_files)

    modified = sorted(
        path for path in old_files & new_files
        if old[path] != new[path]
    )

    unchanged = sorted(
        path for path in old_files & new_files
        if old[path] == new[path]
    )

    print("\n========== FILEWATCH REPORT ==========")

    print("\nADDED FILES:")
    print(added or "None")

    print("\nMODIFIED FILES:")
    print(modified or "None")

    print("\nDELETED FILES:")
    print(deleted or "None")

    print("\nUNCHANGED FILES:")
    print(unchanged or "None")

    print("\n======================================")

    return {
        "added": added,
        "modified": modified,
        "deleted": deleted,
        "unchanged": unchanged
    }


# Main menu
def main():

    TEST_FOLDER.mkdir(parents=True, exist_ok=True)

    while True:

        print("\n====== FILEWATCH MONITOR ======")
        print("1. Create baseline")
        print("2. Check file changes")
        print("3. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            create_baseline(TEST_FOLDER, BASELINE_FILE)

        elif choice == "2":
            check_changes(TEST_FOLDER, BASELINE_FILE)

        elif choice == "3":
            print("Program closed.")
            break

        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()
