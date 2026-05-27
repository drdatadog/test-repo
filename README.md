<div align="center">

# test-repo

[![Python Version](https://img.shields.io/badge/python-3.10%2B-blue)]()
[![License](https://img.shields.io/badge/license-MIT-green)]()
[![Build Status](https://img.shields.io/badge/build-passing-brightgreen)]()
[![Coverage](https://img.shields.io/badge/coverage-80%25-yellowgreen)]()

A modern Python project boilerplate.

</div>

---

## Features

- **Clean Architecture** – Modular and extensible project structure
- **Type-Safe** – Fully type-annotated Python codebase
- **Test-Ready** – Pytest setup with coverage reporting
- **Linted & Formatted** – Ruff for linting and formatting
- **Environment Config** – `.env`-based configuration via python-dotenv
- **Database Support** – SQLAlchemy + Alembic migrations out of the box
- **CLI Ready** – Click-based command-line interface
- **Containerized** – Docker and Docker Compose for local development

## Tech Stack

| Layer          | Technology                                   |
| -------------- | -------------------------------------------- |
| Language       | Python 3.10+                                 |
| Framework      | [FastAPI](https://fastapi.tiangolo.com/)     |
| ORM            | [SQLAlchemy](https://www.sqlalchemy.org/)    |
| Migrations     | [Alembic](https://alembic.sqlalchemy.org/)   |
| Validation     | [Pydantic](https://docs.pydantic.dev/)       |
| CLI            | [Click](https://click.palletsprojects.com/)  |
| Testing        | [pytest](https://docs.pytest.org/)           |
| Linting        | [Ruff](https://docs.astral.sh/ruff/)         |
| Container      | Docker / Docker Compose                      |

---

## Installation

### Prerequisites

- Python 3.10 or higher
- [pip](https://pip.pypa.io/) or [uv](https://docs.astral.sh/uv/)
- [Docker](https://docs.docker.com/) (optional, for containerized setup)
- [PostgreSQL](https://www.postgresql.org/) 14+ (or SQLite for local dev)

### Quick Start

```bash
# Clone the repository
git clone https://github.com/your-org/test-repo.git
cd test-repo

# Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate   # Linux / macOS
# .venv\Scripts\activate    # Windows

# Install dependencies
pip install -e ".[dev]"

# Copy environment template and edit as needed
cp .env.example .env
```

### Docker Setup

```bash
docker compose up --build
```

### Environment Variables

| Variable          | Default            | Description              |
| ----------------- | ------------------ | ------------------------ |
| `DATABASE_URL`    | `sqlite:///dev.db` | Database connection URL  |
| `SECRET_KEY`      | (required)         | Application secret key   |
| `DEBUG`           | `false`            | Enable debug mode        |
| `LOG_LEVEL`       | `INFO`             | Logging level            |
| `ALLOWED_HOSTS`   | `*`                | Comma-separated hosts    |

### Database Setup

```bash
# Run database migrations
alembic upgrade head

# Seed initial data (optional)
python -m app.cli seed
```

---

## Usage

### Running the Application

```bash
# Start the development server
uvicorn app.main:app --reload --port 8000

# Or using the CLI
python -m app.cli serve
```

Visit [http://localhost:8000/docs](http://localhost:8000/docs) for the interactive API documentation (Swagger UI).

### CLI Commands

```bash
# Show available commands
python -m app.cli --help

# Example: run a health check
python -m app.cli health

# Example: seed the database
python -m app.cli seed
```

### API Endpoints

| Method | Path                 | Description           |
| ------ | -------------------- | --------------------- |
| GET    | `/api/v1/health`     | Health check endpoint |
| GET    | `/api/v1/items`      | List all items        |
| POST   | `/api/v1/items`      | Create a new item     |
| GET    | `/api/v1/items/{id}` | Get item by ID        |
| PUT    | `/api/v1/items/{id}` | Update an item        |
| DELETE | `/api/v1/items/{id}` | Delete an item        |

### Configuration

All configuration is managed through environment variables and validated via Pydantic settings. See `app/core/config.py` for the full schema.

```python
from app.core.config import settings

print(settings.DATABASE_URL)   # e.g. "postgresql://user:pass@localhost/db"
print(settings.DEBUG)          # e.g. False
```

---

## Development

### Project Structure

```
test-repo/
├── app/
│   ├── api/              # API route handlers
│   │   ├── v1/           # API version 1 endpoints
│   │   └── deps.py       # Dependency injection
│   ├── core/             # Core configuration and utilities
│   │   ├── config.py     # Pydantic settings
│   │   ├── database.py   # Database engine & session
│   │   └── security.py   # Auth utilities
│   ├── models/           # SQLAlchemy ORM models
│   ├── schemas/          # Pydantic schemas (request/response)
│   ├── services/         # Business logic layer
│   ├── cli.py            # Click CLI entry point
│   └── main.py           # FastAPI application entry point
├── tests/
│   ├── conftest.py       # Shared fixtures
│   ├── unit/             # Unit tests
│   └── integration/      # Integration tests
├── migrations/           # Alembic migration scripts
│   └── versions/
├── scripts/              # Utility scripts
├── docker-compose.yml    # Docker Compose configuration
├── Dockerfile            # Production Docker image
├── pyproject.toml        # Project metadata and tooling config
├── .env.example          # Environment variable template
└── README.md             # This file
```

### Development Workflow

1. **Create a feature branch** from `main`:
   ```bash
   git checkout -b feature/my-feature
   ```

2. **Make changes** and keep them focused.

3. **Run linters and formatters**:
   ```bash
   ruff check .            # Lint
   ruff format .           # Format
   mypy .                  # Type check
   ```

4. **Run tests**:
   ```bash
   pytest                  # All tests
   pytest -v               # Verbose
   pytest --cov=app        # With coverage
   pytest -k "test_name"   # Specific test
   ```

5. **Commit** using conventional commits:
   ```
   feat: add user authentication
   fix: resolve timeout on large payloads
   docs: update API reference
   ```

6. **Push and open a pull request**.

### Testing

This project uses `pytest` with the following plugins:

- `pytest-cov` – Coverage reporting
- `pytest-asyncio` – Async test support

```bash
# Run the full test suite
pytest

# Run with coverage report
pytest --cov=app --cov-report=term-missing

# Run a specific test file
pytest tests/unit/test_models.py
```

### Code Style

- **Formatter**: [Ruff](https://docs.astral.sh/ruff/) with a line length of 100
- **Linter**: Ruff with selected rulesets (`E`, `F`, `I`, `N`, `W`, `UP`, `B`, `A`)
- **Type Checker**: [mypy](https://mypy-lang.org/) in strict mode
- **Pre-commit Hooks**: Enabled via `.pre-commit-config.yaml`

Run all checks with a single command:

```bash
ruff check . && ruff format . --check && mypy .
```

---

## Contributing

We welcome contributions! Please follow these steps:

1. **Check for open issues** or create a new one describing the feature or bug.
2. **Fork the repository** and create a branch from `main`.
3. **Write tests** for any new functionality.
4. **Ensure all checks pass** (lint, type-check, tests).
5. **Submit a pull request** with a clear description of changes.

### Code Review Process

- All PRs require at least one review before merging.
- Automated checks (CI) must pass.
- Maintain or improve test coverage.
- Keep PRs focused on a single concern.

### Reporting Issues

- Use the [GitHub issue tracker](https://github.com/your-org/test-repo/issues).
- Include steps to reproduce, expected behavior, and actual behavior.
- Attach logs, screenshots, or minimal reproduction cases when relevant.

---

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Credits

Developed and maintained by [Your Organization](https://github.com/your-org).

---

<div align="center">
Made with ❤️ by the test-repo team
</div>
