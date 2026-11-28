"""Verify that database initialization creates the events table in a temporary database."""

from app.database import get_connection, initialize_database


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
