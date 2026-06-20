# Curious v2.0

a.k.a Accumulated Traffic Automated System (remake of my Final Project API, which based on DRF)

FastAPI service with async PostgreSQL.



## Requirements

- Python 3.14+
- [uv](https://docs.astral.sh/uv/)
- PostgreSQL (for running the app, not needed for tests)

## Setup

```bash
uv sync
cp .env.example .env  # edit DB credentials
```

`.env` minimal:
```
DB__URI=postgresql+asyncpg://user:password@localhost:5432/arial
```

## Run

```bash
# Dev (hot reload)
uv run fastapi dev main.py

# Prod
uv run python main.py
```

## Test

```bash
uv run pytest
```

## Docker

```bash
# Dev
docker build --target development -t arial:dev .
docker run -p 8000:8000 --env-file .env arial:dev

# Prod
docker build --target production -t arial:prod .
docker run -p 8000:8000 --env-file .env arial:prod
```

[//]: # (## Project structure)

[//]: # ()
[//]: # (```)

[//]: # (.)

[//]: # (├── main.py                  # entrypoint)

[//]: # (├── src/app/)

[//]: # (│   ├── setup/)

[//]: # (│   │   ├── app_factory.py   # FastAPI app builder)

[//]: # (│   │   └── config.py        # settings via pydantic-settings)

[//]: # (│   ├── infrastructure/)

[//]: # (│   │   └── database/)

[//]: # (│   │       └── postgres.py  # async SQLAlchemy engine wrapper)

[//]: # (│   └── presentation/)

[//]: # (│       └── http/controllers/)

[//]: # (│           └── general/)

[//]: # (│               ├── router.py   # /healthz route)

[//]: # (│               └── health.py   # response schema)

[//]: # (└── tests/)

[//]: # (    └── test_health.py)

[//]: # (```)

[//]: # ()
[//]: # (## Endpoints)

[//]: # ()
[//]: # (| Method | Path      | Description  |)

[//]: # (|--------|-----------|--------------|)

[//]: # (| GET    | /healthz  | Health check |)

[//]: # (| GET    | /docs     | Swagger UI   |)

[//]: # (| GET    | /redoc    | ReDoc        |)
