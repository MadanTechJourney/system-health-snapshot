# System Health Snapshot 🖥️

A beginner-friendly Python project that monitors computer disk space, folder sizes, and the five largest files.

## Features
- Checks total, used, and free disk space.
- Calculates folder size.
- Finds the top 5 largest files.
- Displays sizes in KB, MB, and GB.
- Saves timestamped summaries in `health_log.txt`.
- Handles invalid folder paths.

## Technologies Used
- Python 3
- os
- shutil
- datetime

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/MadanTechJourney/system-health-snapshot.git
```

2. Open the project folder:

```bash
cd system-health-snapshot
```

3. Run the program:

```bash
python monitor.py
```

4. Enter a folder path when prompted, for example:

```text
C:\Users\YourName\Downloads
```

Press Enter to scan the current folder.

## Project Structure

```text
system-health-snapshot/
├── monitor.py
├── README.md
├── .gitignore
└── health_log.txt
```

## Learning Outcomes
- Python functions and file handling.
- Working with folders using `os.walk()`.
- Disk monitoring using `shutil`.
- Exception handling and logging.

## Author
**Madan Kumar G**

GitHub: [MadanTechJourney](https://github.com/MadanTechJourney)

⭐ Built as part of my internship learning journey.
