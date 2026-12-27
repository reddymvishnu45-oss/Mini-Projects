# 🐍 Python Mini Projects

A collection of practical Python projects covering file automation, document processing, cryptography, static code analysis, database management, and full-stack web development.

This repository brings together independent projects built to strengthen Python programming, problem-solving, software engineering fundamentals, and deployment experience.

## 🌐 Live Web Applications

These two projects are deployed as public web applications. Each can also be run locally using its own project documentation.

| Project | Description | Technology | Live application |
| --- | --- | --- | --- |
| [💰 Personal Expense Tracker (Ledger)](./Personal%20Expense%20Tracker/) | Manage expenses, analyze monthly and category-wise spending, and export transaction reports. | React, FastAPI, SQLite, Docker | [Open Ledger]((https://mini-projects-a5nr.onrender.com)) |
| [🔍 Python Code Analyzer (CodeLens)](./Python%20Code%20Analyzer/) | Upload Python files or ZIP projects, analyze AST-based code metrics, visualize function complexity, and download a detailed report. | Python, Streamlit, pandas, AST | [Open CodeLens](https://pythonanalyzer.streamlit.app/) |

> **Before publishing this README:** Replace the two example deployment links above with your actual public application URLs.

### 1. Personal Expense Tracker — Ledger

A full-stack expense management application with a responsive React dashboard and a FastAPI REST backend.

**Key features**

- Add, view, update, and delete expenses.
- Monthly and category-wise spending analysis.
- Search, filter, and CSV export.
- SQLite database and input validation.
- Docker-based deployment.

[View source code and setup instructions](./Personal%20Expense%20Tracker/)

### 2. Python Code Analyzer — CodeLens

A modular Streamlit application that performs static source code analysis without executing uploaded Python programs.

**Key features**

- Upload individual Python files, multiple files, or ZIP projects.
- Analyze functions, classes, imports, loops, and conditions.
- Estimate cyclomatic complexity and code quality.
- Detect selected maintainability warnings and syntax errors.
- Visualize metrics and download text reports.

[View source code and setup instructions](./Python%20Code%20Analyzer/)

## 🖥️ Local Python Utilities

The following projects are standalone Python applications intended to run locally. They do not require a public website or hosted backend.

| Project | Description | Main technologies |
| --- | --- | --- |
| [📂 Automatic File Organizer](./Automatic-File-Organizer/) | Automatically organizes files into categorized folders based on extensions, with duplicate-name handling. | Python, os, shutil |
| [🔎 Duplicate File Detector](./Duplicate%20File%20Detector/) | Detects exact duplicate files using SHA-256 hashes and reports potentially recoverable storage. | Python, hashlib, os |
| [💾 Automatic File Backup System](./Automatic%20File%20Backup%20System/) | Creates timestamped full backups manually or at recurring intervals, with backup status reports. | Python, shutil, pathlib, time |
| [📄 PDF Toolkit](./PDF%20Toolkit/) | Merges, splits, rotates, extracts text from, and converts PDF and PowerPoint documents. | Python, PyMuPDF, LibreOffice |
| [🔐 Password Manager](./Password%20Manager/) | Educational local credential vault with master-password authentication, encrypted records, and random password generation. | Python, SQLite, cryptography |

Each project directory contains its own implementation and setup instructions where applicable.

## 🧰 Technology Stack

| Area | Technologies |
| --- | --- |
| Core programming | Python |
| File automation | os, shutil, pathlib, hashlib, tempfile |
| Document processing | PyMuPDF, LibreOffice |
| Security fundamentals | cryptography, Fernet, Scrypt, getpass, secrets |
| Static code analysis | ast, tokenize |
| Web development | Streamlit, React, Vite, FastAPI |
| Database | SQLite |
| Data presentation | pandas, charts, CSV and text reports |
| Deployment | Docker, Render, web application hosting |
| Version control | Git, GitHub |

## 📁 Repository Structure

```text
Mini-Projects/
├── Automatic File Backup System/
├── Automatic-File-Organizer/
├── Duplicate File Detector/
├── Password Manager/
├── PDF Toolkit/
├── Personal Expense Tracker/
├── Python Code Analyzer/
└── README.md
```

## ⚙️ Getting Started

Clone the repository:

```bash
git clone https://github.com/reddymvishnu45-oss/Mini-Projects.git
cd Mini-Projects
```

Open the desired project folder and follow its individual README and dependency instructions.

### Local Python projects

Most standalone projects can be started using their Python entry point:

```bash
python main.py
```

Check the individual project documentation for the correct filename. The backup system, for example, may use automatic_backup.py.

Install any additional Python dependencies listed in a project's requirements.txt:

```bash
pip install -r requirements.txt
```

### Web applications

Use the live application links in the first section of this README, or run the applications locally using their individual setup instructions.

## 🎯 Skills and Learning Outcomes

- Python fundamentals and modular programming.
- File and directory management.
- Recursive traversal and automation.
- Exception handling and debugging.
- Cryptographic hashing and encryption fundamentals.
- Document processing and text extraction.
- Abstract Syntax Tree-based static analysis.
- SQLite database operations and CRUD APIs.
- Frontend and backend integration.
- Dashboard development and data visualization.
- Docker-based deployment and cloud hosting.
- Git and GitHub project documentation.

## ⚠️ Important Notes

- These projects are educational implementations designed for learning and portfolio demonstrations.
- The live Expense Tracker has no user authentication in the original implementation; use sample data only if it remains a public shared demo.
- Free hosting may not preserve SQLite data across application restarts or redeployments.
- Use dummy credentials in the Password Manager. It is not an audited production vault, and its database should never be uploaded to GitHub.
- File operations should be tested on sample directories before working with important data.
- CodeLens reports simplified educational complexity and quality metrics, not comprehensive security or correctness assessments. Analyze confidential source code locally.
- PowerPoint processing may require LibreOffice installed separately.

## 👨‍💻 Author

**Mukkamalla Vishnu Vardhan Reddy**

B.Tech — Computer Science and Engineering

Interested in Python development, Machine Learning, Artificial Intelligence, and AI Engineering.

[GitHub Profile](https://github.com/reddymvishnu45-oss)

## ⭐ Support

If you find these projects useful, consider giving this repository a star.
