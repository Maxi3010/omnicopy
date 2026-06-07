# Omnicopy

Omnicopy is a small FastAPI backend for managing marketing campaigns. It exposes a versioned REST API, persists data with SQLModel, and uses SQLite by default for local development.

## Features

- Versioned API under `/api/v1`
- Campaign CRUD endpoints
- SQLModel models and database sessions
- SQLite support out of the box
- Configurable database connection through environment variables
- Interactive API documentation through FastAPI

## Tech Stack

- Python
- FastAPI
- SQLModel
- SQLite
- Uvicorn

## Project Structure

```text
.
|-- main.py              # FastAPI app, routes, models, database setup
|-- requirements.txt     # Python dependencies
|-- tests/               # API smoke tests
|-- README.md            # Project documentation
`-- .gitignore           # Local files ignored by Git
```

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/Maxi3010/omnicopy.git
cd omnicopy
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

```bash
# Windows PowerShell
.\.venv\Scripts\Activate.ps1

# macOS/Linux
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the App

```bash
uvicorn main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000/api/v1
```

Interactive documentation:

```text
http://127.0.0.1:8000/docs
```

## Tests

Run the smoke tests with:

```bash
pytest
```

The tests use FastAPI's `TestClient` to check the root endpoint and the campaign CRUD flow.

## Configuration

By default, the app creates a local SQLite database named `database.db`.

You can override the database connection with:

```bash
DATABASE_URL=sqlite:///custom.db
```

Or only change the SQLite file name:

```bash
SQLITE_FILE_NAME=local.db
```

On Windows PowerShell:

```powershell
$env:SQLITE_FILE_NAME = "local.db"
uvicorn main:app --reload
```

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/api/v1/` | Health/root response |
| `GET` | `/api/v1/campaigns` | List all campaigns |
| `GET` | `/api/v1/campaigns/{id}` | Get one campaign |
| `POST` | `/api/v1/campaigns` | Create a campaign |
| `PATCH` | `/api/v1/campaigns/{id}` | Update campaign fields |
| `DELETE` | `/api/v1/campaigns/{id}` | Delete a campaign |

## Example Requests

Create a campaign:

```bash
curl -X POST http://127.0.0.1:8000/api/v1/campaigns \
  -H "Content-Type: application/json" \
  -d '{"name": "Spring Campaign", "due_date": "2026-06-30T12:00:00Z"}'
```

Update a campaign:

```bash
curl -X PATCH http://127.0.0.1:8000/api/v1/campaigns/1 \
  -H "Content-Type: application/json" \
  -d '{"name": "Updated Campaign Name"}'
```

List campaigns:

```bash
curl http://127.0.0.1:8000/api/v1/campaigns
```

## Development Notes

- `database.db` is ignored by Git because it is local runtime state.
- `__pycache__` and Python bytecode files are ignored.
- `requirements.txt` lists the direct runtime and test dependencies for the project.
- The app seeds two example campaigns on startup when the campaign table is empty.

## License

No license has been specified yet.
