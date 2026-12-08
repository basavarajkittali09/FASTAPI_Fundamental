# FastAPI Issue Tracker

A small issue-tracking REST API built with FastAPI. It demonstrates CRUD operations, request and response validation with Pydantic, API versioning, JSON-file persistence, middleware, and automatically generated API documentation.

## Features

- Create, list, retrieve, update, and delete issues.
- Validate request and response data with Pydantic schemas.
- Assign each issue a UUID, priority, and status.
- Persist issue records to `data/issues.json`.
- Include an `X-Process-Time` response header with request processing time.
- Configure cross-origin requests with CORS middleware.
- Provide interactive API documentation through Swagger UI and ReDoc.
- Include a separate basic `/items` example in `fundamentals.py`.

## Project Structure

```text
.
├── app/
│   ├── middleware/
│   │   └── timer.py       # Adds the X-Process-Time response header
│   ├── routes/
│   │   └── issues.py     # Versioned issue CRUD endpoints
│   ├── schemas.py        # Pydantic models and enums
│   └── storage.py        # JSON-file read/write helpers
├── data/
│   └── issues.json       # Issue records used by the API
├── fundamentals.py       # Basic health and items API example
├── main.py               # Main FastAPI application
└── requirements.txt      # Python dependencies
```

## Requirements

- Python 3.8 or later (use a version supported by the installed FastAPI release).
- `pip`.

Dependencies are listed in `requirements.txt`.

## Setup and Run

Run these commands from the repository root.

### 1. Create and activate a virtual environment

Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Start the issue-tracker API

```bash
uvicorn main:app --reload
```

The server listens at `http://127.0.0.1:8000` by default. Stop it with `Ctrl+C`.

## API Documentation

With the server running, open:

- Swagger UI: <http://127.0.0.1:8000/docs>
- ReDoc: <http://127.0.0.1:8000/redoc>
- OpenAPI schema: <http://127.0.0.1:8000/openapi.json>

## Issue API

All issue endpoints use the `/api/v1/issues` prefix.

| Method | Path | Description |
|---|---|---|
| `GET` | `/api/v1/issues/` | List all issues |
| `POST` | `/api/v1/issues/` | Create an issue |
| `GET` | `/api/v1/issues/{issue_id}` | Get one issue by ID |
| `PUT` | `/api/v1/issues/{issue_id}` | Update fields on an issue |
| `DELETE` | `/api/v1/issues/{issue_id}` | Delete an issue |

Issue priorities are `low`, `medium`, and `high`. Issue statuses are `open`, `in_progress`, and `closed`. New issues default to `medium` priority and `open` status. The API returns `404 Not Found` when an issue ID does not exist.

Example request to create an issue:

```bash
curl -X POST "http://127.0.0.1:8000/api/v1/issues/" \
  -H "Content-Type: application/json" \
  -d '{"title":"Login page error","description":"Users cannot sign in","priority":"high"}'
```

The create endpoint returns the new issue, including its generated `id` and initial `status`. Use that ID in the other issue routes.

## Data Storage

The API reads and writes `data/issues.json`; no external database is required. Keep this file in place when running the app from the repository root. Changes made through the API are written to this file.

This JSON-file storage is suitable for learning and local demonstrations. It does not provide database transactions or safe coordination for concurrent writes, so a database is a better choice for a deployed or multi-user service.

## Middleware and CORS

The timing middleware adds an `X-Process-Time` header to responses. The current CORS configuration allows all origins, methods, and headers. Restrict `allow_origins`, `allow_methods`, and `allow_headers` to the intended clients before exposing the API in production.

## Optional Fundamentals Example

`fundamentals.py` defines a separate FastAPI app with `/health`, `/items`, and `/items/{item_id}` endpoints. To run that example instead of the issue tracker:

```bash
uvicorn fundamentals:app --reload --port 8001
```

It will be available at `http://127.0.0.1:8001`; its Swagger UI is at `http://127.0.0.1:8001/docs`. The example stores items in memory, so changes are lost when the server restarts.

## Tests

No test suite is currently included in this repository.
