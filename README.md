# System Health Snapshot

A small, beginner-friendly Python program that reports disk space and scans a
folder for its total size and largest files. It uses only Python's standard
library; no extra packages are needed.

## What it reports

- Total, used, and free space on the disk containing the selected folder.
- The combined size of accessible files in that folder and its subfolders.
- Up to five largest accessible files.
- File and folder sizes in readable units (B, KB, MB, GB, and TB).
- The report date and time, plus a one-line summary appended to
  `health_log.txt` after each successful run.

If the entered folder does not exist, the program displays a friendly message
and does not append a log entry. Files that cannot be accessed are skipped.

## Requirements

- Python 3.6 or newer
- No third-party packages

## Run the program

1. Open the project folder in VS Code.
2. Open a terminal with **Terminal > New Terminal**.
3. Run:

   ```powershell
   python monitor.py
   ```

   If `python` is not recognized on Windows, try:

   ```powershell
   py monitor.py
   ```

4. Enter a folder path when prompted, such as:

   ```text
   C:\Users\YourName\Downloads
   ```

   Press Enter without entering a path to scan the current working folder.

The program creates or updates `health_log.txt` in the terminal's current
working folder. Each successful run appends exactly one summary line. The log,
Python bytecode caches, and virtual environment folder are excluded from Git.
