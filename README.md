FILEWATCH – File Integrity Monitoring System

"Python" (https://img.shields.io/badge/Python-3.x-blue)
"Security" (https://img.shields.io/badge/Domain-Cybersecurity-red)
"Testing" (https://img.shields.io/badge/Tests-7%20Passed-success)

Overview

FILEWATCH is a Python-based File Integrity Monitoring (FIM) system designed to identify unauthorized or unexpected changes in files.

It uses SHA-256 cryptographic hashing to monitor file integrity and compare current file states against previously stored baselines.

Features

- SHA-256 Hashing: Generates cryptographic hashes for files.
- Baseline Creation: Stores initial file integrity information.
- Added File Detection: Identifies newly created files.
- Modified File Detection: Detects changes in existing files.
- Deleted File Detection: Identifies missing files.
- Unchanged File Detection: Identifies files that remain intact.
- JSON Storage: Saves baseline information in JSON format.
- Automated Testing: Uses pytest to verify functionality.

Technologies Used

- Python 3
- hashlib
- JSON
- pathlib
- pytest

Project Structure

FILEWATCH/
├── filewatch.py
├── baseline.json
├── test_filewatch.py
├── test_errors.py
├── test_folder/
├── README.md
└── .gitignore

Installation

Clone the repository:

git clone https://github.com/hyyganesh/FileWatch.git
cd FileWatch

Install pytest:

pip install pytest

Usage

Create a baseline:

python filewatch.py baseline test_folder

Check file changes:

python filewatch.py check test_folder

Run automated tests:

python -m pytest -v

Detection Results

FILEWATCH identifies four types of file states:

Status| Description
Added| Newly created files
Modified| Files with changed content
Deleted| Files that no longer exist
Unchanged| Files with matching hashes

Testing

The project has successfully passed 7 automated pytest tests in the development environment.

Test coverage includes:

- Baseline creation
- SHA-256 hashing
- Snapshot generation
- Added file detection
- Modified file detection
- Deleted file detection
- Unchanged file detection

Learning Outcomes

Through this project, I explored:

- File Integrity Monitoring concepts.
- Cryptographic hashing.
- Python file handling.
- Directory and path management.
- JSON-based data storage.
- Automated software testing.
- Practical cybersecurity development.

Future Improvements

- Real-time file monitoring.
- Alert and notification system.
- Detailed activity logging.
- Improved reporting interface.

Author

P. Ganesh

Cybersecurity Student

GitHub: https://github.com/hyyganesh

---

If you find this project useful, consider giving the repository a star!
## Internship

This project was built during the remote [cybersecurity internship](https://www.skill-me-intern.in/internships/cybersecurity?utm_source=github&utm_medium=readme&utm_campaign=project_readme) at [SkillMe](https://www.skill-me-intern.in/?utm_source=github&utm_medium=readme). Each weekly milestone was reviewed and approved by the SkillMe team.

[![SkillMe cybersecurity internship](https://img.shields.io/static/v1?label=SkillMe&message=cybersecurity%20internship&color=4f46e5)](https://www.skill-me-intern.in/portfolio.html?student_id=3479)

Verified Proof of Work: https://www.skill-me-intern.in/portfolio.html?student_id=3479
