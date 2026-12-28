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
