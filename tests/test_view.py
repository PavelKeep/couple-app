from src import view


def test_show_days(capsys):
    view.show_days(100)
    assert "100" in capsys.readouterr().out


def test_show_events(capsys):
    events = [
        {"date": "2026-12-31", "time": "18:00", "title": "Ужин"},
        {"date": "2026-12-30", "time": "12:00", "title": "Кино"}
    ]
    view.show_events(events)
    result = capsys.readouterr().out
    assert result.index("Кино") < result.index("Ужин")


def test_show_files(capsys):
    view.show_files(["documents/document.txt"])
    assert "documents/document.txt" in capsys.readouterr().out


def test_parse_date():
    assert view.parse_date("15.12.2025").isoformat() == "2025-12-15"
    assert view.parse_date("15-12-2025").isoformat() == "2025-12-15"


def test_run(monkeypatch, tmp_path, capsys):
    monkeypatch.setattr(view, "SETTINGS_PATH", tmp_path / "settings.json")
    monkeypatch.setattr(view, "EVENTS_PATH", tmp_path / "events.json")
    answers = iter(["1", "01.12.2025", "2", "31-12-2026",
                    "18:00", "Ужин", "0"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(answers))
    view.run()

    capsys.readouterr()
    answers = iter(["3", "0"])
    view.run()
    result = capsys.readouterr().out
    assert "Дата начала отношений: 01.12.2025" in result
    assert "Ужин" in result
