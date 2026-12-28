
import os
import time
import json
import fnmatch
import hashlib
import logging
from pathlib import Path

# Project configuration
CONFIG_FILE = "config.json"
LOG_FILE = "filewatch.log"


# Logging system
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)


# Load ignore patterns
def load_config():
    with open(CONFIG_FILE, "r") as f:
        return json.load(f)


# Check ignored files
def ignored(path, patterns):
    name = str(path)

    return any(
        fnmatch.fnmatch(name, pattern)
        or any(fnmatch.fnmatch(part, pattern)
               for part in Path(name).parts)
        for pattern in patterns
    )


# Calculate SHA-256 hash
def calculate_hash(filepath):
    sha256 = hashlib.sha256()

    with open(filepath, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


# Scan folder
def scan_folder(folder, patterns):
    files = {}
    incomplete = False

    for root, dirs, filenames in os.walk(folder):
        relative_root = Path(root).relative_to(folder)

        dirs[:] = [
            d for d in dirs
            if not ignored(relative_root / d, patterns)
        ]

        for filename in filenames:
            filepath = Path(root) / filename
            relative = str(filepath.relative_to(folder))

            if ignored(relative, patterns):
                continue

            try:
                files[relative] = calculate_hash(filepath)

            except (PermissionError, FileNotFoundError, OSError) as e:
                incomplete = True
                logging.error("File error %s: %s", relative, e)

    return files, incomplete


# Display alerts
def alert(message):
    print("\033[93m[ALERT] " + message + "\033[0m", flush=True)
    logging.warning(message)


# Continuous monitoring
def watch(folder, interval=5):
    folder = Path(folder).resolve()

    if not folder.is_dir():
        print("Folder does not exist!")
        return

    patterns = load_config()["ignore_patterns"]

    previous, incomplete = scan_folder(folder, patterns)

    if incomplete:
        print("Initial scan incomplete. Fix access errors and restart.")
        return

    print("\n================================")
    print(" FILEWATCH CONTINUOUS MONITOR")
    print("================================")
    print("Folder:", folder)
    print("Interval:", interval, "seconds")
    print("Press Ctrl+C to stop.\n")

    logging.info("Monitoring started: %s", folder)

    try:
        while True:
            time.sleep(interval)

            current, incomplete = scan_folder(folder, patterns)

            added = set(current) - set(previous)
            deleted = set(previous) - set(current)
            modified = {
                f for f in set(current) & set(previous)
                if current[f] != previous[f]
            }

            for f in sorted(added):
                alert("NEW FILE: " + f)

            for f in sorted(modified):
                alert("MODIFIED FILE: " + f)

            if not incomplete:
                for f in sorted(deleted):
                    alert("DELETED FILE: " + f)

            # Preserve earlier hashes for unreadable files
            if incomplete:
                previous.update(current)
            else:
                previous = current

            if not added and not modified and not deleted:
                print("[OK] No changes detected.")

    except KeyboardInterrupt:
        print("\nMonitoring stopped safely.")
        logging.info("Monitoring stopped.")


# Main program
if __name__ == "__main__":

    print("\nFILEWATCH - WEEK 3")
    print("1. Start monitoring")
    print("2. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        folder = input("Enter folder path: ").strip()
        watch(folder, 5)

    else:
        print("Goodbye!")
