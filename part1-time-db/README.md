
# Part 1 — Пример `time-db` в Docker

Этот минимальный сервис раз в N секунд пишет текущий UTC-времштамп в SQLite-базу и печатает лог.

## Структура
- `app.py` — простой скрипт Python.
- `Dockerfile` — сборка контейнера.
- `docker-compose.yml` — запуск через Compose с volume для данных.

## Команды
```bash
# 1) Сборка образа
docker compose build

# 2) Запуск в фоне
docker compose up -d

# 3) Логи
docker compose logs -f

# 4) Остановка
docker compose down
```

### Пояснения к командам
- `docker compose build` — читает Dockerfile, собирает образ `local/time-db:latest`.
- `docker compose up -d` — поднимает сервис в режиме демона; создаёт volume `time_db_data` и монтирует его в `/data` внутри контейнера.
- `docker compose logs -f` — потоково показывает логи контейнера.
- `docker compose down` — останавливает контейнер и сеть (volume остаётся с данными).

### Переменные окружения
- `DB_PATH` — путь к sqlite-файлу внутри контейнера (по умолчанию `/data/time.db`).
- `INTERVAL_SECONDS` — период записи таймстампа (по умолчанию `5`).

### Проверка содержимого БД
```bash
docker exec -it time-db sqlite3 /data/time.db "SELECT * FROM ticks LIMIT 10;"
```
