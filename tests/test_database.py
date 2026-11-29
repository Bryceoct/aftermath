"""Verify database initialization and event persistence using temporary databases."""

from app.database import get_connection, initialize_database, insert_event
from app.schemas import EventCreate


def test_initialize_database_creates_events_table(tmp_path):

    database_path = tmp_path / "test.db"
    initialize_database(database_path)
    initialize_database(database_path)
    connection = get_connection(database_path)

    try:
        columns = connection.execute("PRAGMA table_info(events)").fetchall()
    finally:
        connection.close()

    column_names = []

    for column in columns:
        column_names.append(column[1])

    assert column_names == ["id", "service", "message", "severity", "timestamp"]

    assert len(columns) == 5


def test_insert_event_persists_data(tmp_path):

    database_path = tmp_path / "temp.db"
    initialize_database(database_path)

    event = EventCreate(
        service="payment-service",
        message="Payment provider request timed out.",
        severity="ERROR",
        timestamp="2026-11-28T18:15:00Z",
    )
    event_id = insert_event(event, database_path)

    connection = get_connection(database_path)

    try:
        row = connection.execute(
            """
            SELECT id, service, message, severity, timestamp
            FROM events
            WHERE id = ?
            """,
            (event_id,),
        ).fetchone()

    finally:
        connection.close()

    assert row == (
        event_id,
        "payment-service",
        "Payment provider request timed out.",
        "ERROR",
        "2026-11-28T18:15:00+00:00",
    )


def test_insert_event_preserves_apostrophe(tmp_path):

    database_path = tmp_path / "test.db"
    initialize_database(database_path)

    event = EventCreate(
        service="payment-service",
        message="User's payment failed.",
        severity="ERROR",
        timestamp="2026-11-28T18:15:00Z",
    )
    event_id = insert_event(event, database_path)
    connection = get_connection(database_path)

    try:
        row = connection.execute(
            """
            SELECT id, service, message, severity, timestamp
            FROM events
            WHERE id = ?
            """,
            (event_id,),
        ).fetchone()
    finally:
        connection.close()

    assert row == (
        event_id,
        "payment-service",
        "User's payment failed.",
        "ERROR",
        "2026-11-28T18:15:00+00:00",
    )
