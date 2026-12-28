FILEWATCH – File Integrity Monitoring System
🔐 FileWatch – File Integrity Monitor

A Python-based File Integrity Monitoring System

📌 Project Overview

FileWatch is a Python-based security tool that continuously monitors a folder and detects changes in files using SHA-256 hashing.

It helps identify unauthorized file modifications, newly created files and deleted files.

This project was developed as part of my SkillMe Remote Cybersecurity Internship – Week 3.

🎯 Features

- Continuous Monitoring: Automatically scans folders every 5 seconds.
- File Modification Detection: Detects changes using SHA-256 hashes.
- New File Detection: Identifies newly created files.
- Deleted File Detection: Detects removed files.
- Activity Logging: Records events with timestamps in "filewatch.log".
- Ignore Rules: Ignores unwanted files using configurable patterns.
- Error Handling: Handles permission errors and disappearing files without stopping the monitor.
- Terminal Alerts: Displays coloured alerts when changes are detected.
- Graceful Shutdown: Stops monitoring safely using Ctrl+C.

🛠️ Technologies Used

- Python 3
- hashlib
- os
- time
- json
- fnmatch
- pathlib
- logging

📂 Project Structure

FileWatch/
│
├── monitor.py
├── config.json
├── filewatch.log
├── README.md
│
└── test_folder/
    └── test.txt

⚙️ Configuration

The "config.json" file contains patterns for files and folders to ignore.

Example:

{
    "ignore_patterns": [
        "*.tmp",
        "*.temp",
        ".git",
        "__pycache__",
        "*.pyc"
    ]
}

🚀 How to Run

Step 1: Open the project

Open the FileWatch project in Python 3 or Pydroid 3.

Step 2: Start monitoring

Run:

python monitor.py

Step 3: Select monitoring

Choose option "1" and enter your folder path.

Example:

test_folder

The program will continuously monitor the selected folder every 5 seconds.

Step 4: Stop monitoring

Press Ctrl+C to stop the monitoring process safely.

🧪 Testing Results

The following features were tested:

Test Case| Result
Modified file detection| Passed
New file detection| Passed
Deleted file detection| Passed
Ignored temporary files| Passed
Activity logging| Passed
Simulated permission error| Passed
Clean shutdown| Passed

📝 Logging

All monitoring activities are recorded in:

filewatch.log

Example log entries:

INFO | Monitoring started
WARNING | MODIFIED FILE: file1.txt
WARNING | NEW FILE: newfile.txt
WARNING | DELETED FILE: newfile.txt
ERROR | File error protected.txt: Access denied

🎓 Internship Milestone

Internship: SkillMe Remote Cybersecurity Internship

Project: FileWatch – File Integrity Monitor

Milestone: Week 3 – Continuous Monitoring and Alerts

👨‍💻 Author

Ganesh Pillila

GitHub: https://github.com/hyyganesh

---

Built with Python as part of my cybersecurity learning journey. Learning by building! 🚀

#Cybersecurity #Python #FileIntegrityMonitoring #SkillMe #Internship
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
