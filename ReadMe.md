FILEWATCH – File Integrity Monitoring System

A Python-based File Integrity Monitoring (FIM) tool that detects changes in files using cryptographic hashing.

Features

- Generate file integrity baselines.
- Detect newly added files.
- Identify modified files.
- Detect deleted files.
- Identify unchanged files.
- Store baseline snapshots in JSON.
- Automated testing using pytest.

Technologies Used

- Python 3
- SHA-256 Hashing
- JSON
- Pytest
- pathlib / os

Project Structure

FILEWATCH/
├── filewatch.py
├── baseline.json
├── test_filewatch.py
├── test_folder/
└── README.md

Installation

pip install pytest

Usage

Create a baseline:

python filewatch.py baseline test_folder

Check file changes:

python filewatch.py check test_folder

Run tests:

python -m pytest -v

Detection Categories

- Added Files
- Modified Files
- Deleted Files
- Unchanged Files

Testing

The project currently has 7 passing pytest tests.

Learning Outcomes

- File hashing and integrity monitoring.
- Directory traversal.
- JSON data storage.
- Snapshot comparison using dictionaries and sets.
- Automated testing.

Author

P. Ganesh

Cybersecurity Student
