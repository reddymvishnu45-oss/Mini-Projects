# 🔍 Duplicate File Detector

A Python-based utility that detects duplicate files by comparing their content using the SHA-256 hashing algorithm. The application recursively scans directories, identifies duplicate files regardless of their filenames, and estimates potentially recoverable storage space.

## 🚀 Features

- Recursive scanning of folders and subfolders.
- Content-based duplicate file detection.
- SHA-256 hashing for file comparison.
- Memory-efficient processing of large files.
- Duplicate file size calculation.
- Automatic skipping of symbolic links.
- Exception handling and detailed error reporting.
- Execution summary with file statistics.
- No external dependencies.
- Safe scanning without modifying or deleting files.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| os | File and directory management |
| hashlib | SHA-256 hash generation |
| traceback | Error reporting and debugging |

## ⚙️ How It Works

1. Accepts a directory path from the user.
2. Validates the directory.
3. Recursively scans files using `os.walk()`.
4. Reads each file in binary mode.
5. Generates a SHA-256 hash.
6. Stores file hashes in a dictionary.
7. Compares hashes to identify duplicate files.
8. Calculates the total size of duplicate files.
9. Displays the final scanning summary.

## 📂 Project Structure

```text
Duplicate-File-Detector/
├── main.py
└── README.md
```

## 📥 Installation

Ensure Python 3 is installed on your system.

No additional packages are required because the application uses Python's standard library.

## ▶️ Usage

Navigate to the project directory and execute:

```bash
python main.py
```

Enter the directory path when prompted:

```text
Enter folder path: D:\TestFiles
```

## 📊 Example

### Input Directory

```text
TestFiles/
├── photo.jpg
├── photo_copy.jpg
├── notes.pdf
├── notes_copy.pdf
└── data.csv
```

### Duplicate Detection

| File | Hash | Status |
|---|---|---|
| photo.jpg | a82f91... | Unique |
| photo_copy.jpg | a82f91... | Duplicate |
| notes.pdf | b73d42... | Unique |
| notes_copy.pdf | b73d42... | Duplicate |
| data.csv | c91a63... | Unique |

## 🖥️ Sample Output

```text
==================================================
           DUPLICATE FILE DETECTOR
==================================================

Enter folder path: D:\TestFiles

Scanning files...

[DUPLICATE FOUND]
Original  : D:\TestFiles\photo.jpg
Duplicate : D:\TestFiles\photo_copy.jpg
Size      : 2.50 MB
--------------------------------------------------

[DUPLICATE FOUND]
Original  : D:\TestFiles\notes.pdf
Duplicate : D:\TestFiles\notes_copy.pdf
Size      : 1.20 MB
--------------------------------------------------

==================================================
             SCANNING SUMMARY
==================================================
Files scanned    : 5
Unique files     : 3
Duplicate files  : 2
Items skipped    : 0
Errors           : 0
Duplicate size   : 3.70 MB
==================================================

Program terminated.
```

## 🔐 SHA-256 Hashing

SHA-256 is a cryptographic hashing algorithm that generates a 256-bit hash value, represented as a 64-character hexadecimal string.

Files containing identical data generate identical hashes, even when their filenames are different.

The application reads files in 8192-byte chunks instead of loading entire files into memory, making it suitable for processing large files.

## 🛡️ Exception Handling

The application handles common errors, including:

- FileNotFoundError
- PermissionError
- NotADirectoryError
- ValueError
- OSError
- KeyboardInterrupt
- Other unexpected exceptions

Errors are reported using exception messages and traceback information where applicable.

## 🧠 Concepts Covered

- File handling
- Binary file processing
- Cryptographic hashing
- Dictionaries
- Recursive directory traversal
- Exception handling
- Memory-efficient processing
- Functions
- Path manipulation
- Storage size calculation

## ⚠️ Limitations

- Detects exact duplicates only.
- Cannot detect visually similar images with different binary content.
- Scanning large directories may take considerable time.
- Does not automatically delete duplicate files.
- Estimated duplicate storage may differ from actual recoverable disk space.

## 🔮 Future Enhancements

- Duplicate file deletion with user confirmation.
- Graphical user interface using Tkinter.
- Multithreaded file scanning.
- CSV report generation.
- File extension filters.
- Progress bar and scanning statistics.
- File size-based filtering before hashing.
- Similar image detection.

## 👨‍💻 Author

**Mukkamalla Vishnu Vardhan Reddy**

B.Tech – Computer Science and Engineering

## ⭐ Support

If you find this project useful, consider giving the repository a star.