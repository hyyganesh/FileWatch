
FileWatch – File Integrity Monitor

Project Overview

FileWatch is a Python-based File Integrity Monitoring tool developed as part of the SkillMe Cybersecurity Internship.

It uses the SHA-256 hashing algorithm to calculate file hashes and detect unauthorized or accidental changes in files.

Features

- Calculates SHA-256 hashes of files.
- Supports multiple files in a folder.
- Reads files in binary mode.
- Processes files in 4096-byte chunks.
- Detects file modifications through hash comparison.
- Handles missing or unreadable files without crashing.

Technologies Used

- Python 3
- hashlib
- pathlib
- Pydroid 3

Project Structure

FileWatch/
├── filewatch.py
├── create_files.py
├── modify_file.py
├── test_errors.py
├── README.md
├── test_folder/
│   ├── file1.txt
│   ├── file2.txt
│   ├── file3.txt
│   ├── file4.txt
│   └── file5.txt
└── screenshots/
    ├── 01_original_hashes.jpg
    ├── 02_modified_hashes.jpg
    ├── 03_repeat_hashes.jpg
    └── 04_error_handling.jpg

How It Works

1. The program scans the test folder.
2. It reads each file in binary mode.
3. It calculates the SHA-256 hash using hashlib.
4. It displays the hash of each file.
5. When a file is modified, its hash changes.
6. Unmodified files retain their original hashes.

How to Run

1. Install Python 3.
2. Clone or download this repository.
3. Ensure the test_folder contains the sample files.
4. Run:

python filewatch.py

Testing and Results

The project was tested using five sample text files.

- Original file hashes were generated successfully.
- Changing one character in file1.txt produced a different SHA-256 hash.
- Unchanged files retained their original hashes.
- Repeated hashing of unchanged files produced consistent results.
- Missing-file handling was tested successfully.
- Existing-file hashing was tested successfully.

Ethical and Legal Note

This project is intended for educational purposes and for monitoring files that you own or have permission to inspect.

Do not use this tool to access, monitor, or modify files without proper authorization.

Learning Outcomes

- Understanding SHA-256 cryptographic hashing.
- Learning file integrity monitoring.
- Detecting file modifications using hash comparison.
- Python file handling and exception handling.
- Ethical cybersecurity practices.

Internship Details

Program: SkillMe Cybersecurity Internship
Project: FileWatch – File Integrity Monitor
Week: 1 – Hashing Files in Python
