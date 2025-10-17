# User Profile API (FastAPI)

Lightweight FastAPI application that exposes a small user profile endpoint. The `/me` endpoint returns a static user object plus a random cat fact fetched from the public `catfact.ninja` API.

## Features

- FastAPI application
- Single endpoint: `GET /me` which returns:
  - status: success string
  - user: object containing email, name and stack array
  - timestamp: ISO formatted timestamp
  - fact: random cat fact (from `https://catfact.ninja/fact`)

## Files of interest

- `main.py` — FastAPI app fixture and router registration
- `app/routes.py` — endpoint implementation for `/me`
- `app/schemas.py` — Pydantic response model `ReqResponse`
- `requirements.txt` — Python dependencies

## Requirements

- Python 3.11+ recommended (project was created with Python 3.12 in a venv)
- The project depends on the packages in `requirements.txt`:

```
fastapi
uvicorn
requests
pydantic
```

## Setup (local)

1. Create and activate a virtual environment (optional but recommended):

```bash
python3 -m venv env
source env/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the server using Uvicorn:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Open http://127.0.0.1:8000 in your browser. The root path `/` returns a small welcome object. The automatic API docs are available at:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## API

GET /me

Returns a JSON object matching the `ReqResponse` Pydantic model.

Example response:

```json
{
  "status": "success",
  "user": {
    "email": "ucodimmegwa@gmail.com",
    "name": "Odimmegwa Victor Uchechukwu",
    "stack": ["Python/FastAPI", "JS/NodeJS & NestJS"]
  },
  "timestamp": "2025-10-17T12:34:56.789123",
  "fact": "Cats have five toes on their front paws, but only four toes on their back paws."
}
```

Notes:
- The `fact` property is fetched live from `https://catfact.ninja/fact` using the `requests` library. If that API is unavailable, `fact` may be an empty string.
- The `user` object is static/hard-coded in `app/routes.py`.

## Development notes

- CORS is configured to allow all origins for convenience (see `main.py`). For production, restrict `allow_origins` to trusted domains.
- Consider replacing `requests` with an async HTTP client (e.g., `httpx`) and making the external call asynchronously to avoid blocking the event loop.

## Troubleshooting

- If you get import errors, ensure your virtual environment is active and `pip install -r requirements.txt` completed successfully.
- If port 8000 is already in use, pass a different `--port` to `uvicorn`.

## Licensing & Attribution

This repository is a small demo. The cat facts are provided by `https://catfact.ninja/` and are subject to their terms.

## Contact

Author: Odimmegwa Victor Uchechukwu (ucodimmegwa@gmail.com)
