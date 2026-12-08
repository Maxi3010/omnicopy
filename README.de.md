# Omnicopy

[English](README.md) · **Deutsch**

Omnicopy ist ein kleines FastAPI-Backend zum Verwalten von Marketingkampagnen. Es bietet eine versionierte REST-API, speichert Daten mit SQLModel und nutzt für die lokale Entwicklung standardmäßig SQLite.

## Funktionen

- Versionierte API unter `/api/v1`
- CRUD-Endpunkte für Kampagnen
- SQLModel-Modelle und Datenbank-Sessions
- SQLite ohne weitere Einrichtung
- Datenbankverbindung über Umgebungsvariablen konfigurierbar
- Interaktive API-Doku über FastAPI

## Tech Stack

- Python
- FastAPI
- SQLModel
- SQLite
- Uvicorn

## Projektstruktur

```text
.
|-- main.py              # FastAPI-App, Routen, Modelle, Datenbank-Setup
|-- requirements.txt     # Python-Abhängigkeiten
|-- README.md            # Doku (Englisch)
|-- README.de.md         # Doku (Deutsch)
`-- .gitignore           # Dateien, die Git ignoriert
```

## Loslegen

### 1. Repository klonen

```bash
git clone https://github.com/Maxi3010/omnicopy.git
cd omnicopy
```

### 2. Virtuelle Umgebung anlegen

```bash
python -m venv .venv
```

Aktivieren:

```bash
# Windows PowerShell
.\.venv\Scripts\Activate.ps1

# macOS/Linux
source .venv/bin/activate
```

### 3. Abhängigkeiten installieren

```bash
pip install -r requirements.txt
```

### 4. App starten

```bash
uvicorn main:app --reload
```

Die API ist dann erreichbar unter:

```text
http://127.0.0.1:8000/api/v1
```

Interaktive Doku:

```text
http://127.0.0.1:8000/docs
```

## Konfiguration

Standardmäßig legt die App eine lokale SQLite-Datenbank namens `database.db` an.

Die Datenbankverbindung lässt sich überschreiben mit:

```bash
DATABASE_URL=sqlite:///custom.db
```

Oder nur den Namen der SQLite-Datei ändern:

```bash
SQLITE_FILE_NAME=local.db
```

In Windows PowerShell:

```powershell
$env:SQLITE_FILE_NAME = "local.db"
uvicorn main:app --reload
```

## API-Endpunkte

| Methode | Endpunkt | Beschreibung |
| --- | --- | --- |
| `GET` | `/api/v1/` | Health-/Root-Antwort |
| `GET` | `/api/v1/campaigns` | Alle Kampagnen auflisten |
| `GET` | `/api/v1/campaigns/{id}` | Eine Kampagne abrufen |
| `POST` | `/api/v1/campaigns` | Kampagne anlegen |
| `PATCH` | `/api/v1/campaigns/{id}` | Felder einer Kampagne ändern |
| `DELETE` | `/api/v1/campaigns/{id}` | Kampagne löschen |

## Beispielanfragen

Kampagne anlegen:

```bash
curl -X POST http://127.0.0.1:8000/api/v1/campaigns \
  -H "Content-Type: application/json" \
  -d '{"name": "Spring Campaign", "due_date": "2026-06-30T12:00:00Z"}'
```

Kampagne ändern:

```bash
curl -X PATCH http://127.0.0.1:8000/api/v1/campaigns/1 \
  -H "Content-Type: application/json" \
  -d '{"name": "Updated Campaign Name"}'
```

Kampagnen auflisten:

```bash
curl http://127.0.0.1:8000/api/v1/campaigns
```

## Hinweise zur Entwicklung

- `database.db` ignoriert Git, weil es nur lokaler Laufzeitstand ist.
- `__pycache__` und Python-Bytecode werden ebenfalls ignoriert.
- Ist die Kampagnentabelle beim Start leer, legt die App zwei Beispielkampagnen an.

## Lizenz

Bisher ist keine Lizenz festgelegt.
