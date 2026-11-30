from pydantic import BaseModel, AwareDatetime, Field, ConfigDict
from typing import Literal


class EventCreate(BaseModel):

    model_config = ConfigDict(str_strip_whitespace=True)
    service: str = Field(min_length=1)
    message: str = Field(min_length=1)
    severity: Literal["INFO", "WARNING", "ERROR"]
    timestamp: AwareDatetime


class EventRead(EventCreate):

    id: int
