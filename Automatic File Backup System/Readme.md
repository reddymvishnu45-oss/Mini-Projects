# 💾 Automatic File Backup System

A Python-based command-line utility that creates timestamped backup copies of files and directories. It supports one-time backups and recurring backups at user-defined intervals, preserves previous backup versions, and provides a clear status report for each run.

## 🚀 Features

- Manual folder backup.
- Recurring backups at a specified interval in minutes.
- Recursive copying of files and subdirectories, including empty folders.
- Unique timestamped snapshot directories.
- Preservation of original files and previous backups.
- File metadata preservation where supported by the operating system.
- Temporary-file copying to prevent incomplete copies appearing under final filenames.
- Backup status reports containing copied file counts, skipped items, errors and total data copied.
- Detailed exception handling.
- Protection against selecting a backup destination inside the source directory.
- No third-party Python dependencies.

## 🛠️ Technology Stack

| Module | Purpose |
| --- | --- |
| Python | Core programming language |
| os | Directory traversal and file operations |
| shutil | Copy files and preserve metadata |
| pathlib | File path handling |
| datetime | Timestamp generation |
| time | Recurring backup intervals |
| tempfile | Unique backup folders and temporary copy files |
| stat | Identify regular files |
| traceback | Detailed error reporting |

## ⚙️ Workflow

```mermaid
flowchart TD
    A[Select backup mode] --> B[Enter source and destination]
    B --> C[Validate paths]
    C --> D[Create timestamped backup folder]
    D --> E[Copy files and subfolders]
    E --> F[Write backup status report]
    F --> G{Recurring mode?}
    G -->|Yes| H[Wait for selected interval]
    H --> D
    G -->|No| I[Exit]
```

## 📁 Project Structure

```text
Automatic-File-Backup/
├── automatic_backup.py
└── README.md
```

## 📥 Installation

Install Python 3.8 or later. Python 3.12+ is recommended on Windows for junction detection.

No `pip install` command is required because all dependencies are part of the Python standard library.

## ▶️ Usage

Open the project directory in a terminal and run:

```bash
python automatic_backup.py
```

### Application Menu

```text
==================================================
           AUTOMATIC FILE BACKUP SYSTEM
==================================================
1. Backup once
2. Repeat backup at an interval
3. Exit
```

### One-Time Backup

Select option 1 and provide the source directory and backup destination.

```text
Enter choice: 1
Enter source folder: D:\Documents
Enter backup destination: E:\Backups
```

### Recurring Backup

Select option 2 to perform an immediate backup and repeat it at the specified interval.

```text
Enter choice: 2
Enter source folder: D:\Documents
Enter backup destination: E:\Backups
Backup interval in minutes: 30
```

Keep the terminal and program running. Each interval begins after the previous backup attempt finishes. Press Ctrl+C to stop automatic mode.

## 📂 Example Backup Structure

```text
Backups/
├── Documents_2026-12-26_10-00-00_abcd1234/
│   ├── files/
│   │   ├── notes.pdf
│   │   ├── data.csv
│   │   └── subfolder/
│   └── backup_status.txt
└── Documents_2026-12-26_10-30-00_efgh5678/
    ├── files/
    └── backup_status.txt
```

Each backup uses a unique folder name, even if multiple backups begin in the same second.

## 📊 Sample Backup Summary

```text
==================================================
                 BACKUP SUMMARY
==================================================
Status        : COMPLETE
Source        : D:\Documents
Backup folder : E:\Backups\Documents_2026-12-26_10-00-00_abcd1234
Files copied  : 3
Items skipped : 0
Errors        : 0
Data copied   : 15.40 MB
==================================================
```

### Status Values

| Status | Meaning |
| --- | --- |
| COMPLETE | All encountered eligible files were copied, with no reported errors or skips |
| COMPLETED WITH WARNINGS | Some items were skipped or an error occurred |
| INCOMPLETE | Backup did not reach its final summary |

Review backup status and verify important files before relying on a snapshot.

## 🛡️ Exception Handling

The application handles invalid paths, missing files, permission errors, operating-system errors and unexpected exceptions. Symbolic links and detectable Windows directory junctions are skipped. A failed individual file copy normally does not stop the remaining backup.

## 🧠 Concepts Covered

- File and directory automation
- Recursive traversal
- Full backup snapshots and versioning
- File metadata preservation
- Periodic execution using time.sleep()
- Exception handling
- Temporary files
- Backup reporting

## 🔄 Restoring Files

Locate a completed backup, open its `files` directory and manually copy the required files to a safe restore location. Automatic restoration is not implemented.

## ⚠️ Limitations

- Every run performs a full backup, increasing storage usage over time.
- No automatic cleanup or retention policy is implemented.
- Recurring backups require the Python process to remain running.
- Files actively being modified may not form a consistent snapshot.
- No cryptographic checksum verification, compression, encryption or cloud synchronization is implemented.
- Files marked as skipped or failed are not included; interrupted backups must be checked.
- For protection against a drive failure, use a separate physical drive or suitable independent backup location.

## 🔮 Future Enhancements

- Incremental and differential backups
- SHA-256 verification
- ZIP compression
- Configurable retention policies
- Automatic restoration
- Graphical desktop interface
- Windows Task Scheduler integration
- Cloud storage integration

## 👨‍💻 Author

**Mukkamalla Vishnu Vardhan Reddy**

B.Tech — Computer Science and Engineering

[GitHub Repository](https://github.com/reddymvishnu45-oss/Mini-Projects)
