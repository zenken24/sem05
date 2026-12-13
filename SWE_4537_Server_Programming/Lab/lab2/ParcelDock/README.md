# ParcelDock (SWE 4538, Lab 02)

Parcel tracking API built with FastAPI, SQLModel and PostgreSQL.

## Setup

Requirements: Python 3.10+ (3.13 recommended) and Docker with Compose.

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\\Scripts\\activate
python -m pip install -r requirements.txt
cp .env.example .env             # then set your password in BOTH places
docker compose up -d
docker compose exec db pg_isready -U parceldock_user -d parceldock
fastapi dev main.py
```

Open <http://127.0.0.1:8000/docs>. Tables are created at startup.
PostgreSQL is exposed on host port **5433**.

## Routes

| Method | Path | Purpose |
|---|---|---|
| POST | `/users` | Create a student user |
| POST | `/parcels` | Register a parcel |
| GET | `/parcels` | List parcels, optionally `?status=ready` |
| GET | `/parcels/{parcel_id}` | Read one parcel |
| PUT | `/parcels/{parcel_id}` | Replace the editable fields |
| DELETE | `/parcels/{parcel_id}` | Delete a parcel that has no history |
| POST | `/parcels/{parcel_id}/status` | Move to the next status |
| GET | `/parcels/{parcel_id}/events` | Read the parcel history |

Status order: `registered` → `in_transit` → `ready` → `collected`.

The status route takes `{"status": "in_transit", "actor_id": 1, "note": ""}`.
`actor_id` is the staff ID given by the instructor and must be an existing user.
It is not verified further because authentication is not part of this lab.

## Stopping

`docker compose stop` keeps the data. Do not run `docker compose down -v`
unless you want to delete the database.
