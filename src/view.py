from datetime import date, datetime

from src.counter import count_days
from src.calendar import add_event, sort_events
from src.storage import (
    SETTINGS_PATH, EVENTS_PATH, FILES_DIR,
    save_data, load_data, save_file, list_files
)


def parse_date(value):
    value = value.strip().replace("-", ".")
    return datetime.strptime(value, "%d.%m.%Y").date()


def show_days(days):
    print(f"Вы вместе: {days} дней")


def show_events(events):
    if not events:
        print("Событий пока нет")

    for event in sort_events(events):
        event_date = date.fromisoformat(event["date"])
        display_date = event_date.strftime("%d.%m.%Y")
        print(f'{display_date} {event["time"]} — {event["title"]}')


def show_files(files):
    if not files:
        print("Хранилище пустое")

    for file in files:
        print(file)


def run():
    settings = load_data(SETTINGS_PATH, {})
    events = load_data(EVENTS_PATH, [])
    start_date = settings.get("start_date")

    while True:
        print("\n=== ПРИЛОЖЕНИЕ ДЛЯ ПАР ===")
        start = date.fromisoformat(start_date) if start_date else None
        display_date = start.strftime("%d.%m.%Y") if start else "Не указана"
        print("Дата начала отношений:", display_date)
        show_days(count_days(start))

        print("\n1. Установить дату начала отношений")
        print("2. Добавить событие")
        print("3. Посмотреть календарь событий")
        print("4. Добавить файл в хранилище")
        print("5. Посмотреть сохранённые файлы")
        print("0. Выход")

        choice = input("Выберите действие: ")

        try:
            if choice == "1":
                value = input("Введите дату (ДД.ММ.ГГГГ или ДД-ММ-ГГГГ): ")
                start = parse_date(value)
                count_days(start)
                save_data({"start_date": start.isoformat()}, SETTINGS_PATH)
                start_date = start.isoformat()
                print("Дата сохранена")

            elif choice == "2":
                event_date = input("Дата события (ДД.ММ.ГГГГ): ")
                event_date = parse_date(event_date).isoformat()
                event_time = input("Время события (ЧЧ:ММ): ")
                title = input("Название события: ")
                event = add_event(event_date, event_time, title)
                save_data(events + [event], EVENTS_PATH)
                events.append(event)
                print("Событие сохранено")

            elif choice == "3":
                show_events(events)

            elif choice == "4":
                file = input("Путь к файлу: ").strip().strip('"')
                print("1. Документы")
                print("2. Фотографии")
                folder = input("Выберите папку: ")

                if folder == "1":
                    save_file(file, FILES_DIR / "documents")
                    print("Файл сохранён")
                elif folder == "2":
                    save_file(file, FILES_DIR / "photos")
                    print("Файл сохранён")
                else:
                    print("Неизвестная папка")

            elif choice == "5":
                show_files(list_files(FILES_DIR))

            elif choice == "0":
                print("До свидания!")
                break

            else:
                print("Неизвестная команда")

        except (ValueError, OSError) as error:
            print("Ошибка:", error)
