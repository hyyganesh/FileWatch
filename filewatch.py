
import hashlib
from pathlib import Path

def hash_file(path):
    """Calculate SHA-256 hash of a file."""
    sha256 = hashlib.sha256()

    try:
        with open(path, "rb") as file:
            while True:
                chunk = file.read(4096)

                if not chunk:
                    break

                sha256.update(chunk)

        return sha256.hexdigest()

    except OSError as error:
        print(f"Error reading {path}: {error}")
        return None


def main():
    folder = Path(__file__).resolve().parent / "test_folder"

    if not folder.exists():
        print("Test folder not found!")
        return

    print("\nFILEWATCH - FILE INTEGRITY MONITOR")
    print("=" * 50)

    for file_path in sorted(folder.iterdir()):
        if file_path.is_file():
            result = hash_file(file_path)

            if result:
                print(f"\nFile: {file_path.name}")
                print(f"SHA-256: {result}")

    print("\nScanning completed!")


if __name__ == "__main__":
    main()
