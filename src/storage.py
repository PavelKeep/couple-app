import json
import shutil
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
SETTINGS_PATH = BASE_DIR / "data" / "settings.json"
EVENTS_PATH = BASE_DIR / "data" / "events.json"
FILES_DIR = BASE_DIR / "files"


def save_data(data, path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


def load_data(path, default):
    path = Path(path)

    if not path.exists():
        return default

    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def save_file(file, folder):
    file = Path(file)
    folder = Path(folder)

    if not file.is_file():
        raise FileNotFoundError("Файл не найден")

    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / file.name

    if destination.exists():
        raise FileExistsError("Файл уже существует")

    shutil.copy2(file, destination)

    return destination


def list_files(folder):
    folder = Path(folder)
    files = []

    for file in folder.rglob("*"):
        if file.is_file():
            files.append(file.relative_to(folder).as_posix())

    return sorted(files)
