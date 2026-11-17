# Aftermath

Aftermath is a Python backend project for collecting and correlating software events to help developers reconstruct incident timelines and investigate application failures.

The project is being developed incrementally as a backend engineering portfolio project, with an emphasis on maintainable code, automated testing, and evidence-based incident analysis.

## Current Status

Version 0.1 is in development. The application currently provides a FastAPI health endpoint and an automated test that verifies its HTTP status code and JSON response.

## Technologies

- Python 3.13
- FastAPI
- Uvicorn
- Pytest
- HTTPX2
- Git and GitHub

## Local Setup

Clone the repository and enter the project directory:

```sh
git clone https://github.com/Bryceoct/aftermath.git
cd aftermath
```

Create and activate a virtual environment on macOS:

```sh
python3 -m venv .venv
source .venv/bin/activate
```

Install the dependencies:

```sh
python -m pip install -r requirements.txt
```

## Running the Application

From the project root, start the server:

```sh
python -m uvicorn app.main:app
```

Visit the health endpoint at:

http://127.0.0.1:8000/health

A successful request returns HTTP `200 OK` with this JSON body:

```json
{"status": "ok"}
```

Interactive API documentation is available at:

http://127.0.0.1:8000/docs

Press `Ctrl+C` in the terminal to stop the server.

## Running Tests

With the virtual environment active, run:

```sh
python -m pytest
```

The health endpoint test checks that `GET /health` returns HTTP `200` and the expected JSON body.

## Development Roadmap

- **v0.1** — Project foundation, health endpoint, testing, and documentation.
- **v0.2** — Event ingestion and input validation.
- **v0.3** — Persistent event storage.
- **v0.4** — Event retrieval, filtering, and timeline reconstruction.
- **v0.5** — Event correlation.
- **v0.6** — Incident analysis with supporting evidence.
- **v0.7** — Background processing and reliability improvements.
- **v0.8** — PostgreSQL, Docker, and deployment preparation.
- **v1.0** — Tested and documented portfolio release.

The roadmap may evolve as development progresses.

## Current Limitations

- Event ingestion, storage, and incident analysis are planned features.
- The application currently exposes a health endpoint.
- Deployment and production security configuration are pending.