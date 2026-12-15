import pytest
from src.storage import save_data, load_data, save_file, list_files


def test_save_load_settings(tmp_path):
    path = tmp_path / "settings.json"
    data = {"start_date": "2025-12-01"}

    save_data(data, path)

    assert load_data(path, {}) == data


def test_save_load_events(tmp_path):
    path = tmp_path / "events.json"
    data = [
        {
            "date": "2026-12-31",
            "time": "18:00",
            "title": "Ужин"
        }
    ]

    save_data(data, path)

    assert load_data(path, []) == data


def test_load_missing_data(tmp_path):
    path = tmp_path / "events.json"

    assert load_data(path, []) == []


def test_save_file(tmp_path):
    file = tmp_path / "document.txt"
    file.write_text("Test", encoding="utf-8")

    folder = tmp_path / "storage"
    result = save_file(file, folder)

    assert result.exists()
    assert result.read_text(encoding="utf-8") == "Test"


def test_missing_file(tmp_path):
    file = tmp_path / "missing.txt"
    folder = tmp_path / "storage"

    with pytest.raises(FileNotFoundError):
        save_file(file, folder)


def test_duplicate_file(tmp_path):
    file = tmp_path / "document.txt"
    file.write_text("Test", encoding="utf-8")

    folder = tmp_path / "storage"
    save_file(file, folder)

    with pytest.raises(FileExistsError):
        save_file(file, folder)


def test_list_files(tmp_path):
    folder = tmp_path / "storage"

    assert list_files(folder) == []

    file = tmp_path / "document.txt"
    file.write_text("Test", encoding="utf-8")

    save_file(file, folder / "documents")

    assert list_files(folder) == ["documents/document.txt"]
