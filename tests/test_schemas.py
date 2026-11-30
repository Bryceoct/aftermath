"""Verify event validation rules and whitespace trimming in EventCreate."""

from app.schemas import EventCreate, EventRead
import pytest
from pydantic import ValidationError


def test_event_strips_whitespace():

    event = EventCreate(
        service="payment-processing  ",
        message=" Payment Processing System Down   ",
        severity="ERROR",
        timestamp="2026-11-17T10:25:59-05:00",
    )

    assert event.service == "payment-processing"
    assert event.message == "Payment Processing System Down"


def test_event_rejects_invalid_severity():

    with pytest.raises(ValidationError):
        EventCreate(
            service="payment-processing",
            severity="DEBUG",
            message=" Payment Processing System Down",
            timestamp="2026-11-17T10:25:59-05:00",
        )


def test_event_rejects_blank_service():

    with pytest.raises(ValidationError):
        EventCreate(
            service="    ",
            severity="ERROR",
            message="Payment Processing System Down",
            timestamp="2026-11-17T10:25:59-05:00",
        )


def test_event_rejects_blank_message():
    with pytest.raises(ValidationError):
        EventCreate(
            service="payment-processing",
            severity="ERROR",
            message=" ",
            timestamp="2026-11-17T10:25:59-05:00",
        )


def test_event_rejects_timestamp_without_timezone():
    with pytest.raises(ValidationError):
        EventCreate(
            service="payment-processing",
            severity="ERROR",
            message="Payment Processing System Down",
            timestamp="2026-11-17T10:25:59",
        )


def test_event_read_requires_id():
    with pytest.raises(ValidationError):
        EventRead(
            service="payment-processing",
            message="Payment Processing System Down",
            severity="ERROR",
            timestamp="2026-11-17T10:25:59-05:00",
        )
