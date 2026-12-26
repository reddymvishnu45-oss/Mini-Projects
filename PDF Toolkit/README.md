# 📄 PDF Toolkit

A Python-based command-line application for automating common PDF document management tasks. Built using PyMuPDF, the toolkit provides a single menu-driven interface for merging, splitting, extracting, rotating, and converting PDF documents.

## 🚀 Features

| Feature | Description |
| --- | --- |
| Merge PDFs | Combine multiple PDF files into one document |
| Split PDF | Save each page as an individual PDF |
| Extract Text | Extract selectable text into a UTF-8 text file |
| Extract Pages | Save a selected range of pages as a new PDF |
| PDF Information | Display page count, file size, title, author and creator |
| Rotate PDF | Rotate all pages by 90°, 180° or 270° |
| PDF to Images | Render PDF pages as PNG images at 150 DPI |

- Menu-driven command-line interface.
- Input and file path validation.
- Exception handling and detailed traceback reporting.
- Protection against overwriting existing output files.
- Source PDFs are not modified.

## 🛠️ Technology Stack

| Technology | Purpose |
| --- | --- |
| Python | Core programming language |
| PyMuPDF | PDF processing and image rendering |
| pathlib | File and directory management |
| traceback | Error reporting and debugging |

## 📁 Project Structure

```text
PDF-Toolkit/
├── main.py
├── requirements.txt
└── README.md
```

## 📥 Installation

Make sure Python is installed, then open a terminal in the project directory.

```bash
pip install -r requirements.txt
```

Alternatively, install the PDF library directly:

```bash
pip install pymupdf
```

## ▶️ Usage

Run the application:

```bash
python main.py
```

Choose an operation from the menu and follow the prompts.

```text
=============================================
                PDF TOOLKIT
=============================================
1. Merge PDFs
2. Split PDF
3. Extract Text
4. Extract Pages
5. PDF Information
6. Rotate PDF
7. PDF to Images
8. Exit
=============================================
Enter choice:
```

Example: select option 4, provide a PDF path, enter the starting and ending page numbers, and choose a new output PDF path. Page numbers start at 1.

## 📂 Output Files

| Operation | Output |
| --- | --- |
| Merge, extract pages, rotate | User-specified new PDF |
| Split PDF | Folder named document_split |
| Extract text | document_extracted.txt |
| PDF to images | Folder named document_images containing PNG files |
| PDF information | Terminal output |

Here, document represents the input filename without its extension. Automatically generated outputs are placed beside the source file. Existing output files or output folders are rejected rather than overwritten.

## 🛡️ Exception Handling

The application handles invalid input, missing files, existing output files, permission errors, keyboard interruptions and unexpected exceptions. Tracebacks provide additional diagnostic information for unexpected failures.

## 🧠 Concepts Covered

- File and directory handling
- Functions and modular programming
- Dictionary-based menu dispatch
- Context managers
- Exception handling
- Text and metadata extraction
- Document automation
- Image rendering

## 💡 Applications

- Combining documents and reports
- Extracting study notes and selected pages
- Automating document workflows
- Preparing text for NLP and RAG applications

## ⚠️ Limitations

- Extracts embedded text only; OCR is not implemented for scanned documents.
- Password-protected PDFs may require additional handling.
- Large PDF files can require substantial memory and time.
- Interrupted operations can leave partial output files or directories.
- Rotating PDFs applies the chosen rotation to every page.

## 🔮 Future Enhancements

- OCR support for scanned PDFs
- PDF compression
- Password-protected PDF support
- Watermarking
- Drag-and-drop desktop interface
- Batch processing and progress reporting

## 👨‍💻 Author

**Mukkamalla Vishnu Vardhan Reddy**

B.Tech — Computer Science and Engineering

[GitHub Repository](https://github.com/reddymvishnu45-oss/Mini-Projects)
