# Aftermath

Aftermath is a Python backend project for collecting and correlating software events to help developers reconstruct incident timelines and investigate application failures.

The project is being developed incrementally as a backend engineering portfolio project, with an emphasis on maintainable code, automated testing, and evidence-based incident analysis.

## Current Status

Version 0.1 is complete, and v0.2 adds event submission and input validation. The application provides a health endpoint and a `POST /events` endpoint, with 11 automated tests covering health checks, event schema validation, and event submission responses.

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

## Event Submission

Send a JSON request to `POST /events` to submit a software event.

All four fields are required:

- `timestamp` — The event’s date and time, including a timezone.
- `service` — The software component that reported the event.
- `severity` — One of `INFO`, `WARNING`, or `ERROR`.
- `message` — A description of what happened.

### Example Request Body

```json
{
  "timestamp": "2026-11-27T18:15:00Z",
  "service": "payment-service",
  "severity": "ERROR",
  "message": "Payment provider request timed out."
}
```

### Responses

A valid request returns HTTP `200 OK` with the validated event as JSON. Surrounding whitespace is removed from `service` and `message`.

Invalid requests return HTTP `422` with validation details identifying the affected fields. Examples include missing required fields, blank messages, unsupported severity values, and timestamps without timezone information.

Events are currently validated and returned to the caller. Persistent storage is planned for v0.3.

## Running Tests

With the virtual environment active, run:

```sh
python -m pytest
```

The test suite covers the health endpoint, event schema validation, and event submission. Tests verify successful responses, whitespace trimming, and rejection of invalid severity values, missing required fields, blank text, and timestamps without timezone information.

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

- Submitted events are validated and returned to the caller. Persistent storage is planned for v0.3.
- Event retrieval, correlation, and incident analysis are planned features.
- Deployment and production security configuration are pending.
