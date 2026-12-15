import pytest
from src.calendar import add_event, sort_events


def test_add_event():
    event = add_event("2026-12-31", "18:00", "Ужин")

    assert event == {
        "date": "2026-12-31",
        "time": "18:00",
        "title": "Ужин"
    }


def test_invalid_date():
    with pytest.raises(ValueError):
        add_event("2026-02-30", "18:00", "Ужин")


def test_invalid_time():
    with pytest.raises(ValueError):
        add_event("2026-12-31", "25:00", "Ужин")


def test_empty_title():
    with pytest.raises(ValueError):
        add_event("2026-12-31", "18:00", "")


def test_sort_events():
    event1 = add_event("2026-12-31", "18:00", "Ужин")
    event2 = add_event("2026-12-30", "12:00", "Кино")
    event3 = add_event("2026-12-31", "10:00", "Прогулка")

    assert sort_events([event1, event2, event3]) == [
        event2, event3, event1
    ]
