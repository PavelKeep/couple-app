from datetime import datetime


def add_event(date, time, title):
    date = datetime.strptime(date, "%Y-%m-%d")
    time = datetime.strptime(time, "%H:%M")

    if not title.strip():
        raise ValueError("Название события не указано")

    return {
        "date": date.strftime("%Y-%m-%d"),
        "time": time.strftime("%H:%M"),
        "title": title.strip()
    }


def sort_events(events):
    return sorted(events, key=lambda event: (event["date"], event["time"]))
