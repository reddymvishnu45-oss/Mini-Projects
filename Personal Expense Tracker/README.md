# Ledger — Personal Expense Tracker

A full-stack, local-first expense manager built with Python, FastAPI, SQLite, React and Vite. Record, update, review, and delete expenses through a responsive dashboard.

## Features

- Add, edit, view and delete expenses (with deletion confirmation).
- Dashboard with total spending, number of transactions and average expense.
- Category breakdown and monthly spending reports.
- Filter all views by month, category and search text.
- Export matching expenses to CSV.
- Persistent local SQLite storage.
- Validated inputs, parameterized SQL, rollback on database errors, detailed server logging and user-facing error messages.
- Integer paise storage to avoid floating-point loss in the database.

## Architecture

```text
React (Vite)  -->  FastAPI REST API  -->  SQLite
localhost:5173    localhost:8000        backend/expenses.db
```

The Vite development proxy forwards requests from /api to FastAPI. Reports are calculated in the frontend using the API data.

## Project structure

```text
expense-tracker/
├── backend/
│   ├── main.py
│   ├── requirements.txt
│   └── test_api.py
├── frontend/
│   ├── src/
│   │   ├── main.jsx
│   │   └── styles.css
│   ├── index.html
│   ├── package.json
│   ├── package-lock.json
│   └── vite.config.js
├── .gitignore
└── README.md
```

## Requirements

- Python 3.10 or later
- Node.js 20 or later and npm
- Two VS Code terminals

## Run locally (Windows PowerShell)

Extract the ZIP, open the expense-tracker folder in VS Code.

### Terminal 1 — backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn main:app --reload --port 8000
```

Using the virtual environment's Python directly avoids PowerShell activation-policy issues.

API docs: http://127.0.0.1:8000/docs

### Terminal 2 — frontend

Open another terminal at the expense-tracker root:

```powershell
cd frontend
npm install
npm run dev
```

Open http://localhost:5173 (or the URL printed by Vite). Keep both terminals running.

For Linux/macOS substitute `.venv/bin/python` for the Windows virtual environment executable.

## API endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /api/health | Health check |
| GET | /api/expenses | List all expenses |
| POST | /api/expenses | Add an expense |
| PUT | /api/expenses/{id} | Replace expense details |
| DELETE | /api/expenses/{id} | Delete an expense |

Example request body:

```json
{
  "title": "Lunch",
  "amount": "120.50",
  "category": "Food",
  "date": "2026-12-26"
}
```

Amounts are returned as decimal strings; values in SQLite are stored as integer paise. The database and its table are created automatically when the backend starts. The dashboard begins empty; add your own expenses. This standalone project creates a new database/table rather than importing the earlier command-line tracker.

## Testing

From the backend directory, with the virtual environment created:

```powershell
.\.venv\Scripts\python.exe -m pip install httpx
.\.venv\Scripts\python.exe -m unittest -v test_api
```

The tests use a temporary database, not your actual expense data. To validate the frontend build, run `npm run build` in frontend.

## Troubleshooting

- API error: ensure the backend terminal is still running on port 8000.
- npm not recognized: install Node.js, then reopen VS Code.
- Port occupied: stop the conflicting process or update both the backend port and the proxy in vite.config.js.
- Database errors: see the backend terminal for the full traceback; verify the backend directory is writable.
- If installation fails, verify the internet connection and Python/Node versions.

## Limitations

This is a single-user, local learning project. It does not have account authentication, cloud sync or bank integration. Do not expose it directly to the public internet without adding authentication, authorization, HTTPS and deployment protections. Reports cover the currently selected filters; CSV exports only matching transactions. Back up the SQLite database when the server is stopped.

## Author

Mukkamalla Vishnu Vardhan Reddy — B.Tech CSE
