# 📂 Automatic File Organizer

A simple Python automation tool that organizes files into categorized folders based on their file extensions. It reduces manual effort, keeps directories clean, and handles duplicate filenames without overwriting existing files.

## 🚀 Features

- Automatically organizes files based on their extensions.
- Creates category folders dynamically.
- Handles duplicate filenames by adding numerical suffixes.
- Supports case-insensitive file extensions.
- Skips directories, symbolic links and the running Python script.
- Handles unexpected errors using exception handling.
- Displays detailed debugging information using traceback.
- Provides an execution summary.
- Requires no external dependencies.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| os | File and directory management |
| shutil | File movement operations |
| traceback | Error reporting and debugging |

## 📁 Supported File Categories

| Category | Extensions |
|---|---|
| Images | JPG, JPEG, PNG, GIF, WEBP, SVG |
| Documents | PDF, DOCX, DOC, TXT, PPTX, MD |
| Videos | MP4, MKV, AVI, MOV |
| Audio | MP3, WAV, AAC |
| Archives | ZIP, RAR, 7Z, TAR, GZ |
| Code | PY, JAVA, CPP, HTML, JS, CSS |
| Datasets | CSV, XLSX, JSON, XLS |
| Applications | EXE, MSI, APK |
| Others | Unsupported file extensions |

## ⚙️ How It Works

1. Accepts a folder path from the user.
2. Validates the specified directory.
3. Scans the files inside the directory.
4. Extracts each file's extension.
5. Identifies the appropriate category.
6. Creates the destination folder if required.
7. Checks for duplicate filenames.
8. Moves the file into its respective folder.
9. Displays successful and failed operations.
10. Generates a final organization summary.

## 📂 Project Structure

```text
Automatic-File-Organizer/
├── main.py
└── README.md
```

## 📥 Installation

Make sure Python 3 is installed on your system.

No additional packages are required because this project uses Python's standard library.

## ▶️ Usage

Open the terminal inside the project directory and run:

```bash
python main.py
```

Enter the folder path when prompted:

```text
Enter folder path: D:\TestFiles
```

## 📊 Before and After Organization

### Before

```text
TestFiles/
├── photo.jpg
├── report.pdf
├── music.mp3
├── movie.mp4
├── data.csv
└── script.py
```

### After

```text
TestFiles/
├── Images/
│   └── photo.jpg
├── Documents/
│   └── report.pdf
├── Audio/
│   └── music.mp3
├── Videos/
│   └── movie.mp4
├── Datasets/
│   └── data.csv
└── Code/
    └── script.py
```

## 🖥️ Sample Output

```text
=============================================
          AUTOMATIC FILE ORGANIZER
=============================================

Enter folder path: D:\TestFiles

Starting file organization...

[SUCCESS] photo.jpg -> Images/photo.jpg
[SUCCESS] report.pdf -> Documents/report.pdf
[SUCCESS] music.mp3 -> Audio/music.mp3
[SUCCESS] movie.mp4 -> Videos/movie.mp4
[SUCCESS] data.csv -> Datasets/data.csv
[SUCCESS] script.py -> Code/script.py

=============================================
           ORGANIZATION SUMMARY
=============================================
Files organized : 6
Items skipped   : 0
Files failed    : 0
=============================================

Program terminated.
```

## 🛡️ Exception Handling

The application handles the following exceptions:

| Exception | Description |
|---|---|
| FileNotFoundError | Specified file or directory does not exist |
| NotADirectoryError | Provided path is not a directory |
| PermissionError | Access to a file or directory is denied |
| shutil.Error | File movement operation fails |
| OSError | Operating system-related errors |
| ValueError | Invalid user input |
| KeyboardInterrupt | User manually stops execution |
| Exception | Other unexpected errors |

## 🧠 Concepts Covered

- File handling
- Directory management
- Dictionaries
- Functions
- Conditional statements
- Loops
- Exception handling
- Path manipulation
- String formatting
- Python automation

## ⚠️ Limitations

- Organizes only files directly inside the selected directory.
- Does not provide an undo feature.
- Does not detect duplicate file contents.
- Files are physically moved, not copied.

Test the application using a sample folder before organizing important files. Avoid selecting system directories or software project folders.

## 🔮 Future Enhancements

- Graphical user interface using Tkinter.
- Recursive folder organization.
- Automatic scheduled organization.
- Custom file categories.
- Undo functionality.
- File activity logging.
- Preview mode before moving files.

## 👨‍💻 Author

**Mukkamalla Vishnu Vardhan Reddy**

B.Tech – Computer Science and Engineering

## ⭐ Support

If you find this project useful, consider giving the repository a star.