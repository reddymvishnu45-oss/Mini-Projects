# 💰 Ledger — Personal Expense Tracker

A full-stack expense management application built with React, FastAPI, and SQLite. Track daily spending, manage expense records, and visualize spending patterns from a responsive dashboard.

## 🚀 Live Demo

- **[Open Expense Tracker](https://mini-projects-a5nr.onrender.com)**
- **[Swagger API Documentation](https://mini-projects-a5nr.onrender.com/docs)**
- **[Backend Health Check](https://mini-projects-a5nr.onrender.com/api/health)**


## ✨ Features

- Add, view, update, and delete expenses.
- View total spending, transaction count, and average expense.
- Analyze category-wise and monthly spending.
- Search and filter transactions.
- Export filtered expenses to CSV.
- Responsive desktop and mobile interface.
- Input validation and exception handling.
- SQLite database with amounts stored as integer paise.
- Docker-based deployment on Render.

## 🛠️ Technology Stack

| Layer | Technology |
| --- | --- |
| Frontend | React, Vite, CSS |
| Backend | Python, FastAPI, Uvicorn |
| Database | SQLite |
| Validation | Pydantic |
| Testing | Python unittest |
| Deployment | Docker, Render |
| Version control | Git, GitHub |

## 🏗️ Architecture

```mermaid
flowchart LR
    A[React Dashboard] -->|REST API / JSON| B[FastAPI]
    B -->|SQL Queries| C[(SQLite)]
```

The deployed FastAPI service serves the compiled React frontend and the REST API from the same domain.

## 📂 Project Structure

```text
Personal Expense Tracker/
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
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

The database is created automatically when the backend starts.

## ⚙️ Run Locally

Requirements: Python 3.10+, Node.js 20+, and npm.

Open the project folder in VS Code.

### Terminal 1 — Backend (Windows PowerShell)

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn main:app --reload
```

Backend: http://127.0.0.1:8000

### Terminal 2 — Frontend

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173 or the URL printed by Vite. Keep both terminals running.

## 🔌 REST API

| Method | Endpoint | Operation |
| --- | --- | --- |
| GET | /api/health | Check API status |
| GET | /api/expenses | List expenses |
| POST | /api/expenses | Create an expense |
| PUT | /api/expenses/{id} | Update an expense |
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

## 🌐 Deployment

The application is configured for a single Render Web Service using Docker. Docker builds the React frontend, installs Python dependencies, and runs FastAPI. Both the frontend and API use the same public URL.

## ⚠️ Limitations

- The current application is a single-user demonstration without authentication.
- On Render's free plan, SQLite data can be lost when the service restarts, spins down, or redeploys.
- Use sample expenses only on the public demo.
- For production use, implement authentication, authorization, and durable database storage.

## 🔮 Future Enhancements

- User registration and login.
- PostgreSQL database integration.
- Budget goals and spending alerts.
- Recurring expenses.
- Advanced financial reports.

## 👨‍💻 Author

**Mukkamalla Vishnu Vardhan Reddy**

B.Tech — Computer Science and Engineering

[GitHub Repository](https://github.com/reddymvishnu45-oss/Mini-Projects)
