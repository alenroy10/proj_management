# Mini Project Management API + Dashboard

A simple system for managing users, projects, and tasks.

## Stack

- Backend: FastAPI + SQLAlchemy + Alembic + PostgreSQL
- Auth: JWT (Bearer token)
- Frontend: Next.js (minimal UI)
- Containers: Docker + Docker Compose

## Architecture

Backend uses a layered structure:

- `app/api/routes`: HTTP layer (request/response and status codes)
- `app/services`: business logic + transactions
- `app/repositories`: DB access queries
- `app/models`: SQLAlchemy entities
- `app/schemas`: Pydantic validation contracts
- `alembic/`: database migrations

This keeps controllers thin and logic testable.

## ER Diagram

```mermaid
erDiagram
    USERS ||--o{ PROJECTS : creates
    USERS ||--o{ TASKS : assigned_to
    PROJECTS ||--o{ TASKS : contains

    USERS {
      int id PK
      string name
      string email UK
      string hashed_password
      enum role
    }

    PROJECTS {
      int id PK
      string name
      string description
      int created_by FK
    }

    TASKS {
      int id PK
      string title
      string description
      enum status
      int project_id FK
      int assigned_to FK
      date due_date
    }
```

## Setup (Local)

1. Clone and open the project root.
2. Create backend env:
   - Copy `backend/.env.example` to `backend/.env`
3. Create frontend env:
   - Copy `frontend/.env.example` to `frontend/.env`
4. Start PostgreSQL (local or Docker).
5. Backend setup:
   - `cd backend`
   - `python -m venv .venv`
   - `.venv\\Scripts\\activate` (Windows) or `source .venv/bin/activate` (Linux/macOS)
   - `pip install -r requirements.txt`
   - `alembic upgrade head`
   - `python -m app.seed`
   - `uvicorn app.main:app --reload`
6. Frontend setup:
   - `cd frontend`
   - `npm install`
   - `npm run dev`
7. Open:
   - API docs: `http://localhost:8000/docs`
   - Dashboard: `http://localhost:3000`

## Setup (Docker)

1. Ensure env files exist:
   - `backend/.env`
   - `frontend/.env`
2. Run:
   - `docker compose up --build`
3. Run migration and seed in backend container:
   - `docker exec -it pm_backend alembic upgrade head`
   - `docker exec -it pm_backend python -m app.seed`

## Default Login

- Email: `admin@example.com`
- Password: `admin123`

## API Documentation

Swagger/OpenAPI:

- Swagger UI: `GET /docs`
- ReDoc: `GET /redoc`

### Auth

- `POST /api/v1/auth/login`

### Users

- `POST /api/v1/users` (admin only)
- `GET /api/v1/users?page=1&size=10` (admin only)

### Projects

- `POST /api/v1/projects` (admin only)
- `GET /api/v1/projects?page=1&size=10`
- `PUT /api/v1/projects/{project_id}` (admin only)
- `DELETE /api/v1/projects/{project_id}` (admin only)

### Tasks

- `POST /api/v1/tasks`
- `PATCH /api/v1/tasks/{task_id}/assign`
- `PATCH /api/v1/tasks/{task_id}/status`
- `GET /api/v1/tasks?page=1&size=10&project_id=&status=&assigned_to=`

### Notes

- Pagination supported via `page` and `size`
- Filters supported on task listing
- Validation errors return `422`
- Auth errors return `401`
- Access errors return `403`
- Not found returns `404`
- Conflict (duplicate email) returns `409`

## Required Submission Artifacts

- Postman collection: `docs/Project-Management-API.postman_collection.json`
- Env examples:
- `backend/.env.example`
- `frontend/.env.example`
- README: this file

## Important Config Notes

- For local run, backend DB URL can stay on `localhost`.
- For Docker run, `docker-compose.yml` overrides backend `DATABASE_URL` to use `postgres` service host automatically.
- If frontend runs on another origin, update `CORS_ORIGINS` in backend env.
