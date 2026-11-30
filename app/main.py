from fastapi import FastAPI, Depends
from app.schemas import EventCreate, EventRead
from pathlib import Path
from app.database import get_database_path, insert_event

app = FastAPI()


# Match GET /health and return a basic repsonse to confirm the API is running.
@app.get("/health")
def health():
    return {"status": "ok"}


# Math POST /events, validate the JSON body using EventCreate,
# and return the validated event as JSON.
@app.post("/events")
def create_event(event: EventCreate, database_path: Path = Depends(get_database_path)):
    event_id = insert_event(event, database_path)
    return EventRead(id=event_id, **event.model_dump())
