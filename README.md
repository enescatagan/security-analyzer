# Security Analyzer

> **Status: Active Development (WIP)** — Core security log ingestion, Elasticsearch indexing, Query DSL search API, global error handling, and unit test suites are implemented. Anomaly detection, authentication, and CI automation are planned next.

A layered Django REST Framework & Elasticsearch backend service for ingesting, storing, indexing, and searching structured security event logs.

## Architecture

```text
Client Request
     │
     ▼
DRF Views (views.py) ──► Input Validation (serializers.py / search_serializers.py)
     │
     ▼
Value Object (SearchFilters @dataclass)
     │
     ▼
Service Layer (services.py) ──► Structured Logging & Orchestration
     ├──► Django ORM (SecurityLog model)
     └──► Query DSL Builder (queries.py) ──► Elasticsearch Adapter (elastic.py)
                                                       │
                                                       ▼
                                          Elasticsearch 8 (security-logs index)
                                                       │
                                        (on error) ──► Global Handler (handlers.py → 503 / 500 JSON)
```

## Implemented Features

- **Log Ingestion & Persistence:** Create and list `SecurityLog` records (`ip_address`, `event_type`, `severity`, `created_at`) via Django REST Framework and Django Admin.
- **Elasticsearch Indexing & Query DSL:** Automatically indexes newly created logs into the `security-logs` index and dynamically constructs Elasticsearch `bool`/`must` and `range` queries.
- **Validated Search, Filtering, Pagination & Sorting:** Supports filtering by `severity`, `event_type`, and ISO-8601 date ranges (`date_from`, `date_to`), with pagination (`page`, `page_size`) and multi-field sorting.
- **Resilient Error Handling:** Translates Elasticsearch connection and indexing failures into standardized JSON responses (`503 Service Unavailable` / `500 Internal Server Error`) via a custom DRF exception handler.
- **Testing & Code Quality:** Unit tests for query builders and service layer logic using `pytest`, `pytest-django`, and `unittest.mock`, backed by `ruff`, `black`, and `pre-commit`.

## API Reference

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/logs/` | List stored security logs |
| `POST` | `/api/logs/` | Validate, persist, and index a new security log |
| `GET` | `/api/logs/search/` | Search indexed logs in Elasticsearch with filters, sorting, and pagination |

### Example: Create a Security Log (`POST /api/logs/`)
```json
{
  "ip_address": "192.168.1.100",
  "event_type": "failed_login",
  "severity": "high"
}
```
*Valid `severity` values:* `low`, `medium`, `high`, `critical`.

### Query Parameters (`GET /api/logs/search/`)

| Parameter | Type | Default | Description |
| :--- | :--- | :---: | :--- |
| `severity` | `string` | — | Filter by severity level |
| `event_type` | `string` | — | Filter by event type |
| `date_from` | `datetime` (ISO 8601) | — | Lower bound for `created_at` |
| `date_to` | `datetime` (ISO 8601) | — | Upper bound for `created_at` |
| `page` | `int` (`>= 1`) | `1` | Page number |
| `page_size` | `int` (`1–100`) | `20` | Results per page |
| `sort` | `enum` | `-created_at` | One of `created_at`, `-created_at`, `severity`, `-severity`, `event_type`, `-event_type` |

### Standardized Error Response Example (`503 Service Unavailable`)
```json
{
  "success": false,
  "error": {
    "code": "elasticsearch_unavailable",
    "message": "Elasticsearch is currently unavailable."
  }
}
```

## Tech Stack

- **Backend:** Python 3.12, Django 6, Django REST Framework, `django-environ`
- **Search & Storage:** Elasticsearch 8.14 (Docker), SQLite (local development)
- **Testing & Tooling:** `pytest`, `pytest-django`, `ruff`, `black`, `pre-commit`, Docker Compose

## Project Structure

```text
security-analyzer/
├── backend/
│   ├── .env.example              # Environment variable template
│   ├── manage.py
│   ├── config/                   # Django settings, URLs, ASGI/WSGI
│   └── logs/
│       ├── models.py             # SecurityLog ORM model
│       ├── admin.py              # Django admin configuration
│       ├── serializers.py        # Log CRUD serializer
│       ├── search_serializers.py # Search query parameter validation
│       ├── search_filters.py     # SearchFilters dataclass value object
│       ├── queries.py            # Elasticsearch Query DSL builder
│       ├── elastic.py            # Elasticsearch client adapter
│       ├── services.py           # Business logic & structured logging
│       ├── exceptions.py         # Custom domain exceptions
│       ├── handlers.py           # Global DRF exception handler
│       ├── views.py              # REST API views
│       ├── urls.py               # App URL routes
│       └── tests/
│           ├── test_queries.py   # Query builder unit tests
│           └── test_services.py  # Service layer unit tests (mocked ES)
├── docker-compose.yml            # Single-node Elasticsearch 8.14.3
├── pyproject.toml                # Ruff & Black configuration
├── pytest.ini                    # Pytest & Django test config
├── .pre-commit-config.yaml
├── requirements.txt
└── README.md
```

## Local Setup

### 1. Clone & Create Virtual Environment
```bash
git clone https://github.com/enescatagan/security-analyzer.git
cd security-analyzer
python -m venv .venv

# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS / Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

### 2. Configure Environment Variables
Copy `backend/.env.example` to `backend/.env`:

```env
DEBUG=True
SECRET_KEY=replace-with-a-local-secret-key
ELASTICSEARCH_URL=http://localhost:9200
```

### 3. Start Elasticsearch (Docker)
```bash
docker compose up -d
```

### 4. Run Migrations & Start the API Server
```bash
python backend/manage.py migrate
python backend/manage.py runserver
```

The API will be available at `http://127.0.0.1:8000/api/logs/`.

## Running Tests & Quality Checks

```bash
# Run unit tests (Elasticsearch calls are mocked)
pytest

# Lint & format checks
ruff check .
ruff format --check .
```

## Roadmap

- [ ] Add integration tests for API views and global exception responses
- [ ] Move Elasticsearch indexing to asynchronous background tasks (Celery / Redis) to decouple write latency
- [ ] Add API authentication, permissions, and OpenAPI/Swagger documentation (`drf-spectacular`)
- [ ] Introduce security rule evaluation & anomaly detection (e.g., brute-force login spikes by IP)
- [ ] Switch primary relational storage to PostgreSQL and add GitHub Actions CI (`pytest` + `ruff`)