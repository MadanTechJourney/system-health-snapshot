# System Health Snapshot 🖥️

A beginner-friendly Python project that monitors computer disk space, folder sizes, and the five largest files.

## Features

- Checks total, used, and free disk space.
- Calculates the total size of a folder.
- Finds the top 5 largest files in a folder.
- Displays file sizes in KB, MB, and GB.
- Saves timestamped summaries in `health_log.txt`.
- Handles invalid folder paths with friendly error messages.

## Technologies Used

- Python 3
- `os`
- `shutil`
- `datetime`

## How to Run

1. **Clone the repository:**

   ```bash
   git clone https://github.com/MadanTechJourney/system-health-snapshot.git
   ```

2. **Open the project folder:**

   ```bash
   cd system-health-snapshot
   ```

3. **Run the program:**

   ```bash
   python monitor.py
   ```

4. **Enter the folder path** when prompted. For example:

   ```text
   C:\Users\YourName\Downloads
   ```

   Press Enter to scan the current project folder.

## Project Structure

```text
system-health-snapshot/
├── monitor.py
├── README.md
└── .gitignore
```

**Note:** `health_log.txt` is automatically created when the program runs successfully.

## Learning Outcomes

- Understanding Python functions and file handling.
- Working with folders using `os.walk()`.
- Monitoring disk space using `shutil`.
- Handling exceptions and saving logs.

## Author

**Madan Kumar G**

GitHub: [MadanTechJourney](https://github.com/MadanTechJourney)

⭐ Built as part of my internship learning journey.
