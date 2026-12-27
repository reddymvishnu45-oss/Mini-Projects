# 🔍 CodeLens — Python Static Code Analyzer

CodeLens is a Python-based web application that analyzes source code without executing it. Built using Streamlit and Python's Abstract Syntax Tree (AST) module, it evaluates code structure, estimates function complexity, identifies selected maintainability issues, and generates downloadable text reports.

## 🚀 Features

- Upload individual or multiple Python files (.py).
- Upload Python projects as ZIP archives.
- Analyze functions, classes, imports, loops, and conditional statements.
- Count physical, blank, comment-only, and approximate code lines.
- Estimate cyclomatic complexity for individual functions.
- Detect long functions, high complexity, and bare except statements.
- Display file and function metrics in interactive tables.
- Visualize function complexity with a bar chart.
- Calculate a custom educational code quality score.
- Report syntax errors and file-processing failures.
- Preview and download a detailed text analysis report.
- Modular architecture with separate analysis, upload processing, reporting, and interface components.

## 🛠️ Technology Stack

| Technology | Purpose |
| --- | --- |
| Python | Core programming language |
| Streamlit | Web interface and dashboard |
| pandas | Tabular analysis and presentation |
| ast | Static source code analysis |
| tokenize | Source encoding detection |
| zipfile | ZIP project processing |
| io | In-memory file handling |
| pathlib | Archive path inspection |
| datetime | Report timestamps |

## 📂 Project Structure

```text
CodeLens/
├── main.py
├── analyzer.py
├── complexity.py
├── file_handler.py
├── report_generator.py
├── requirements.txt
├── .gitignore
├── README.md
└── samples/
    ├── simple.py
    └── complex.py
```

## 📦 Module Responsibilities

| File | Responsibility |
| --- | --- |
| main.py | Streamlit interface, upload controls, dashboard, charts, report download |
| analyzer.py | AST parsing, code metrics, warning detection, and quality scoring |
| complexity.py | Estimated function complexity using the AST visitor pattern |
| file_handler.py | Input validation, source decoding, ZIP handling, and analysis orchestration |
| report_generator.py | Format individual file reports and project summary as plain text |
| samples/ | Example Python programs for testing the analyzer |

## 🏗️ Application Architecture

```mermaid
flowchart TD
    A[User uploads Python or ZIP files] --> B[main.py: Streamlit]
    B --> C[file_handler.py]
    C --> D[analyzer.py]
    D --> E[complexity.py]
    E --> D
    D --> C
    C --> B
    B --> F[Dashboard and charts]
    B --> G[report_generator.py]
    G --> H[Download analysis_report.txt]
```

Source files inside ZIP archives are read in memory, rather than extracted to the server filesystem. The application parses code but does not import or execute it.

## 📥 Installation

Ensure Python is installed and open a terminal in the project folder.

```bash
pip install -r requirements.txt
```

The requirements file should contain:

```text
streamlit
pandas
```

## ▶️ Run the Application

```bash
streamlit run main.py
```

Open the URL displayed in the terminal, typically https://pythonanalyzer.streamlit.app/

1. Upload one or more Python files, or a ZIP archive containing a project.
2. Click **Analyze Code**.
3. Review file statistics, function complexity, warnings, and errors.
4. Preview the complete report.
5. Download the text report.

## 🧮 Complexity Analysis

CodeLens initializes each function's estimated complexity at 1 and adds points for selected decision-making AST nodes, including if statements, loops, exception handlers, conditional expressions, Boolean operators, and comprehensions.

A simplified example:

```python
def check_age(age):
    if age >= 18:
        return True
    return False
```

The estimated complexity is 2: one base point plus the if statement.

Nested functions and classes are not included in their enclosing function's complexity; functions defined within them are analyzed separately.

## 📊 Code Quality Scoring

| Warning | Condition |
| --- | --- |
| Long function | Function exceeds 50 physical lines |
| High complexity | Estimated complexity is 10 or greater |
| Bare except | An exception handler has no explicit exception type |

The file score is a custom educational metric:

```text
Quality score = max(0, 100 - 5 * number_of_warnings)
```

The dashboard displays the average score across successfully analyzed files.

## 📄 Sample Report

Illustrative output:

```text
CODELENS - PYTHON CODE ANALYSIS
======================================================================
PROJECT SUMMARY
----------------------------------------------------------------------
Files analyzed: 2
Functions: 3
Warnings: 0
Errors: 0
Average score: 100.00/100

======================================================================
FILE: simple.py
======================================================================
FUNCTION ANALYSIS
add | Line: 1 | Length: 2 | Complexity: 1
multiply | Line: 5 | Length: 2 | Complexity: 1

WARNINGS
No warnings detected.
```

The downloadable report provides a project summary, individual file metrics, function details, warnings, and reported errors.

## 🛡️ Input Validation and Exception Handling

- Maximum 2 MiB per Python source file.
- Maximum 25 MiB per upload and total analyzed source data.
- Maximum 200 Python source files and 2,000 entries per ZIP archive.
- Unsupported archive members and common dependency/cache folders are skipped.
- Syntax errors and invalid archives are reported without executing uploaded code.
- ZIP contents are analyzed in memory.
- Errors from one uploaded file normally do not prevent processing of other uploads.

These limits are application-level safeguards, not a hardened public-service sandbox.

## 🌐 Deployment

The Streamlit application can run locally or be published on a compatible Streamlit hosting service. Include the public URL here after successful deployment.

Keep code confidential by running the app locally when analyzing private projects. In a hosted deployment, uploaded source code is processed on the server.

## 🧠 Concepts Covered

- Abstract Syntax Trees (AST)
- Static code analysis
- Cyclomatic complexity
- Object-oriented programming and the visitor pattern
- Modular application architecture
- File uploads and ZIP handling
- Data visualization
- Report generation
- Exception handling
- Python web application development

## ⚠️ Limitations

- Code quality scores and complexity metrics are simplified educational estimates.
- Line counts are approximate, particularly for multiline strings.
- Not every Python control-flow construct is included in the complexity formula.
- Does not perform full linting, type checking, or security vulnerability detection.
- Public deployment requires appropriate resource limits and security review.
- The app does not execute or modify uploaded Python source files.

## 🔮 Future Enhancements

- Export reports to CSV, JSON, or PDF.
- Detect unused imports and variables.
- Integrate Ruff, Pylint, or Radon.
- Add more code metrics and comparison charts.
- AI-assisted code review and refactoring suggestions.
- GitHub repository analysis.

## 👨‍💻 Author

**Mukkamalla Vishnu Vardhan Reddy**

B.Tech — Computer Science and Engineering

[GitHub Repository](https://github.com/reddymvishnu45-oss/Mini-Projects)
