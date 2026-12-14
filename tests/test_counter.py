from datetime import date, timedelta

import pytest

from src.counter import count_days


def test_count_days_simple():
    start_date = date.today() - timedelta(days=100)
    assert count_days(start_date) == 100


def test_count_days_today():
    assert count_days(date.today()) == 0


def test_count_days_empty():
    assert count_days(None) == 0


def test_count_days_future():
    start_date = date.today() + timedelta(days=1)
    with pytest.raises(ValueError):
        count_days(start_date)
