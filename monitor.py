import os
import shutil
from datetime import datetime


def human_size(num_bytes):
    """Convert bytes into a readable KB, MB, or GB value."""
    size = float(num_bytes)
    units = ["B", "KB", "MB", "GB", "TB"]

    for unit in units:
        if size < 1024 or unit == "TB":
            return f"{size:.1f} {unit}"
        size = size / 1024

    return f"{size:.1f} TB"


def disk_usage(path):
    """Return total, used, and free disk space in GB."""
    usage = shutil.disk_usage(path)
    total = usage.total / (1024 ** 3)
    used = usage.used / (1024 ** 3)
    free = usage.free / (1024 ** 3)
    return total, used, free


def folder_size(path):
    """Calculate the total size of all accessible files in a folder."""
    total_size = 0

    for root, directories, files in os.walk(path):
        directories.sort()
        for name in files:
            file_path = os.path.join(root, name)

            try:
                total_size += os.path.getsize(file_path)
            except (PermissionError, OSError):
                # Skip files that cannot be accessed.
                continue

    return total_size


def largest_files(path, n):
    """Return up to n largest accessible files as (size, filepath) tuples."""
    files_found = []

    for root, directories, files in os.walk(path):
        directories.sort()
        for name in files:
            file_path = os.path.join(root, name)

            try:
                size = os.path.getsize(file_path)
                files_found.append((size, file_path))
            except (PermissionError, OSError):
                continue

    files_found.sort(key=lambda item: item[0], reverse=True)
    return files_found[:n]


def main():
    print("=" * 50)
    print("           SYSTEM HEALTH SNAPSHOT")
    print("=" * 50)

    folder_path = input(
        "Enter the folder path to scan (press Enter for current folder): "
    ).strip()

    if folder_path == "":
        folder_path = os.getcwd()

    folder_path = os.path.abspath(os.path.expanduser(folder_path))

    if not os.path.isdir(folder_path):
        print("\nSorry, that folder does not exist. Please check the path.")
        return

    # Check the disk containing the selected folder.
    drive_path = os.path.splitdrive(folder_path)[0] + os.sep
    if not drive_path.strip(os.sep):
        drive_path = os.sep

    total, used, free = disk_usage(drive_path)
    free_percent = (free / total) * 100 if total > 0 else 0

    size = folder_size(folder_path)
    biggest = largest_files(folder_path, 5)

    now = datetime.now()
    timestamp = now.strftime("%Y-%m-%d %H:%M:%S")

    print("\nREPORT TIME:", timestamp)
    print("\nDISK SPACE")
    print("-" * 50)
    print(f"Total space : {total:.2f} GB")
    print(f"Used space  : {used:.2f} GB")
    print(f"Free space  : {free:.2f} GB ({free_percent:.1f}%)")

    print("\nFOLDER INFORMATION")
    print("-" * 50)
    print("Scanned folder:", folder_path)
    print("Folder size   :", human_size(size))

    print("\nTOP 5 LARGEST FILES")
    print("-" * 50)

    if biggest:
        for index, (file_size, file_path) in enumerate(biggest, start=1):
            print(f"{index}. {human_size(file_size)} - {file_path}")
    else:
        print("No accessible files found in this folder.")

    # Append exactly one summary line for this successful run.
    log_line = (
        f"{timestamp} | Free disk: {free_percent:.1f}% | "
        f"Folder size: {human_size(size)}\n"
    )

    with open("health_log.txt", "a", encoding="utf-8") as log_file:
        log_file.write(log_line)

    print("\nA summary has been saved to health_log.txt.")
    print("=" * 50)


if __name__ == "__main__":
    main()
