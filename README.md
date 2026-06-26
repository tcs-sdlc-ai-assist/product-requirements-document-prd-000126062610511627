# TaskFlow API

A RESTful task management API built with **FastAPI** and **SQLite**.

---

## Setup

### 1. Create a virtual environment

```bash
python -m venv .venv
```

### 2. Activate the virtual environment

**Linux / macOS:**

```bash
source .venv/bin/activate
```

**Windows:**

```cmd
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

```bash
cp .env.example .env
```

Edit `.env` as needed (the defaults work out of the box for local development).

### 5. Run the server

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8080
```

The API will be available at **http://localhost:8080**.

Interactive API docs are served automatically at **http://localhost:8080/docs**.

---

## API Endpoints

| Method   | Path                  | Description                                      |
| -------- | --------------------- | ------------------------------------------------ |
| `GET`    | `/`                   | Root liveness probe — returns `{"status": "ok"}` |
| `GET`    | `/health`             | Health / monitoring endpoint                     |
| `POST`   | `/api/tasks`          | Create a new task                                |
| `GET`    | `/api/tasks`          | List tasks (optional query: `completed`, `sort_by`, `search`) |
| `GET`    | `/api/tasks/{task_id}`| Get a single task by ID                          |
| `PATCH`  | `/api/tasks/{task_id}`| Partially update a task                          |
| `DELETE` | `/api/tasks/{task_id}`| Delete a task                                    |

---

## Environment Variables

| Variable           | Description                                      | Default                    |
| ------------------ | ------------------------------------------------ | -------------------------- |
| `DATABASE_URL`     | Database connection URL (SQLite for local dev)    | `sqlite:///./taskflow.db`  |
| `PORT`             | Port the server listens on                        | `8080`                     |
| `SEED_ON_STARTUP`  | Seed demo data on startup (`true` / `false`)      | `true`                     |

All variables are documented in `.env.example`.

---

## Project Structure

```
app/
├── core/
│   ├── config.py          # Settings (pydantic-settings)
│   └── database.py        # SQLModel engine & session
├── models/
│   └── task.py            # TaskModel (SQLModel table)
├── schemas/
│   └── task.py            # Pydantic request/response schemas
├── services/
│   └── task_service.py    # Business logic layer
├── repositories/
│   └── task_repository.py # Data-access layer
├── routers/
│   ├── health.py          # Liveness probes
│   └── tasks.py           # Task CRUD endpoints
└── main.py                # Application entry point
```

---

## License

This project is **private and proprietary**. All rights reserved.
