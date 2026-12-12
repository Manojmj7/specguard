# SpecGuard Core (v0.1.0)

## Overview

SpecGuard Core is a deterministic rule validator exposed via FastAPI using Pydantic v2 `StrictInt`.

Currently implemented rule:
- **R-EVT-001**: `attendee_count` must be an exact integer in `[1, 100]` (inclusive).
- Rejects out-of-range integers (`0`, `101`, negative values) and non-integer types without silent coercion (`"2"`, `null`, `2.0`, `2.5`, `true`, `false`).

## Tech Stack

- Python 3.12, `uv`
- FastAPI, Pydantic v2
- `pytest`, `httpx`

## Setup & Run

```bash
uv sync
uv run uvicorn app.main:app --reload
```

Interactive API docs: `http://127.0.0.1:8000/docs`

## Endpoints

- **`GET /health`** — returns `200 OK` with `{"status": "ok"}`.
- **`POST /validate`** — validates `attendee_count` against `R-EVT-001`. Returns `200 OK` for valid integers in `[1, 100]` and `422 Unprocessable Entity` for invalid types or bounds.

Valid request (`200 OK`):

```bash
curl -X POST http://127.0.0.1:8000/validate \
  -H "Content-Type: application/json" \
  -d '{"attendee_count": 25}'
```

Response:

```json
{"rule_id": "R-EVT-001", "valid": true, "attendee_count": 25}
```

Invalid request (`422 Unprocessable Entity`):

```bash
curl -X POST http://127.0.0.1:8000/validate \
  -H "Content-Type: application/json" \
  -d '{"attendee_count": "2"}'
```

## Run Tests

```bash
uv run pytest -v
```

## Current Status & Limitations

Only the deterministic `R-EVT-001` validator, FastAPI `/health` and `/validate` endpoints, and `pytest` unit/API tests are implemented.

Not implemented yet (planned next):
- Database persistence
- Authentication / authorization
- PDF chunking
- Live LLM RAG
- LangGraph agent nodes