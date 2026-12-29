
# FileWatch – File Integrity Monitor

## Project Description
FileWatch is a Python-based file integrity monitoring tool.
It uses SHA-256 hashing to detect added, modified and deleted files.

## Features
- SHA-256 file hashing
- Baseline creation and comparison
- Added file detection
- Modified file detection
- Deleted file detection
- Continuous folder monitoring
- Timestamp-based logging
- Error handling
- HTML integrity dashboard
- Change history report

## Project Files
- filewatch.py – Main monitoring program
- baseline.json – Saved file baseline
- filewatch.log – Monitoring activity log
- test_filewatch.py – Automated tests
- report.py – Dashboard and report generator
- integrity_report.html – Generated report
- test_folder – Files being monitored

## How to Run

1. Open the project in Python.
2. Run the baseline command to create a baseline.
3. Run the check command to detect changes.
4. Run the watch command for continuous monitoring.
5. Run report.py to generate the HTML dashboard.
6. Open integrity_report.html in a browser.

## Limitations

1. If an attacker changes both the monitored file and baseline,
   unauthorized changes may not be detected.
   Reduction: Protect the baseline and keep secure backups.

2. File permission restrictions can prevent scanning.
   Reduction: Use appropriate permissions and log access errors.

3. The monitoring tool may miss changes while it is not running.
   Reduction: Keep monitoring active and perform regular checks.

4. SHA-256 hashes detect changes but do not identify who made them.
   Reduction: Use additional access and audit logging.

## Ethical Note

This tool is intended only for folders and systems
owned by the user or monitored with written permission.

Unauthorized monitoring or scanning is not permitted.

## Technologies Used
- Python
- hashlib
- pathlib
- json
- logging
- HTML and CSS

## Author
Ganesh Pillila
