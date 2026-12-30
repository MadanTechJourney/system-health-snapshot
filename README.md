# System Health Snapshot

A beginner-friendly Python project that creates a quick report about disk space and folder sizes.

## Features

- Displays total, used, and free disk space.
- Calculates the total size of files in a selected folder.
- Finds the five largest accessible files.
- Displays file sizes in readable units.
- Adds a timestamped summary to `health_log.txt`.
- Handles a folder path that does not exist with a friendly message.
- Uses only Python standard-library modules.

## Requirements

- Python 3
- No third-party packages required

## How to run

1. Open this folder in VS Code.
2. Open the VS Code terminal (`Terminal` -> `New Terminal`).
3. Run:

   ```bash
   python monitor.py
   ```

   If `python` does not work on Windows, try:

   ```bash
   py monitor.py
   ```

4. Enter a folder path when prompted, for example:

   ```text
   C:\Users\YourName\Downloads
   ```

5. Press Enter without typing a path to scan the current project folder.

The program creates or updates `health_log.txt` in the current working directory. Each successful run appends one summary line.

## Modules used

- `os` - walks through folders and reads file information.
- `shutil` - checks disk usage.
- `datetime` - adds the report timestamp.

## Note

Some files may be inaccessible because of system permissions. The program skips those files and continues scanning.
