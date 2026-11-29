from fastapi import FastAPI
from app.schemas import EventCreate

app = FastAPI()

# Match GET /health and return a basic repsonse to confirm the API is running.
@app.get("/health")
def health():
    return {"status": "ok"}

# Math POST /events, validate the JSON body using EventCreate,
# and return the validated event as JSON.
@app.post("/events")
def create_event(event: EventCreate):
    return event
