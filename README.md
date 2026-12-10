# TaskTracker API

## 1. Project Overview

TaskTracker API is a simple REST API built with Python and Flask. It allows users to create tasks, list tasks, mark tasks as completed, and check application health.

## 2. Technologies Used

- Python 3.12
- Flask 3.0.3
- Git
- GNU Make
- Pytest
- Ruff
- Black

## 3. Project Structure

```text
tasktracker-api/
├── app/
│   ├── __init__.py
│   └── tasks.py
├── docs/
│   └── reports/
├── scripts/
│   └── check_toolbox.sh
├── tests/
├── .gitignore
├── Makefile
├── requirements.txt
├── requirements-dev.txt
├── setup.sh
└── README.md
## 4. Installation

Create and activate the virtual environment and install dependencies:

    make install

## 5. Running the Application

Start the development server:

    make run

The API will be available at http://127.0.0.1:5000.

Check application health:

    curl http://127.0.0.1:5000/health

Expected response:

    {"status":"ok","version":"0.1.0"}

## 6. Makefile Commands

| Command | Description |
|---|---|
| make help | Show available commands |
| make install | Install dependencies |
| make run | Start the development server |
| make test | Run tests |
| make lint | Run code quality checks |
| make format | Format Python files |
| make clean | Remove virtual environment and caches |

## 7. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Check application health |
| GET | /tasks | List all tasks |
| POST | /tasks | Create a task |
| PATCH | /tasks/<id>/complete | Mark a task as completed |

## 8. Team Members

- Daphne Tchamgoue
- [Partner's Name]

## 9. License

This project was developed for the SWE 3402 DevOps Laboratory.
