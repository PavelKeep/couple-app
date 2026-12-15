# Архитектура приложения

## 1. Декомпозиция на модули

| Модуль | Назначение |
|---|---|
| counter | Расчёт количества дней с начала отношений |
| calendar | Создание и сортировка событий |
| storage | Сохранение и загрузка данных и файлов |
| view | Отображение информации и взаимодействие с пользователем |
| account | Общий аккаунт и синхронизация (не реализован) |

Каждый модуль имеет одну основную ответственность.
Взаимодействие осуществляется через интерфейсы
с минимальным количеством зависимостей.

## 2. Схема архитектуры MVP

```mermaid
flowchart TD
    main[main.py] --> view[view]
    view --> counter[counter]
    view --> calendar[calendar]
    view --> storage[storage]
    storage --> data[data/]
    storage --> files[files/]
```

## 3. Интерфейсы модулей

### counter.py

- count_days(start_date) — количество дней.

### calendar.py

- add_event(date, time, title) — событие.
- sort_events(events) — отсортированный список событий.

### storage.py

- save_data(data, path) — сохранение данных, без возврата.
- load_data(path, default) — загруженные данные.
- save_file(file, folder) — путь к сохранённому файлу.
- list_files(folder) — список файлов.

### view.py

- parse_date(value) — объект даты.
- show_days(days) — вывод на экран, без возврата.
- show_events(events) — вывод на экран, без возврата.
- show_files(files) — вывод на экран, без возврата.
- run() — управление приложением, без возврата.

### account.py (следующий инкремент)

- connect_partner(user_id) — статус подключения.
- sync_data(data) — актуальные данные.

## 4. Трассируемость требований

| US | Требование | Модуль | Функции |
|---|---|---|---|
| 1 | Счётчик дней | counter, storage, view | count_days, parse_date, save_data, load_data, show_days |
| 2 | Календарь | calendar, storage, view | add_event, sort_events, save_data, load_data, show_events |
| 3 | Хранилище | storage, view | save_file, list_files, show_files |
| 4 | Общий аккаунт | account (не реализован) | connect_partner, sync_data |

## 5. Хранение данных

Дата начала отношений сохраняется в data/settings.json.

Календарные события сохраняются в data/events.json.

Документы сохраняются в files/documents/.

Фотографии сохраняются в files/photos/.

Пользовательские данные исключены из Git через .gitignore.

## 6. Запуск приложения

main.py вызывает функцию run() модуля view.

Модуль view обеспечивает взаимодействие пользователя
с остальными модулями приложения.