from fastapi import FastAPI
from app.schemas import EventCreate

app = FastAPI()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/events")
def create_event(event: EventCreate):
    return event
