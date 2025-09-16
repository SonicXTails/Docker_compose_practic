
# Part 2 — Трёхкомпонентное приложение: FastAPI + Postgres + Adminer

## Быстрый старт
```bash
docker compose -f docker-compose.yml up -d --build
# API: http://localhost:8000/docs
# Adminer: http://localhost:8080  (Server: db, User: postgres, Pass: postgres, DB: postgres)
```

### Проверка взаимодействия с внешним клиентом
Это API доступно с твоего хоста (не из Docker), т.е. **внешнее** приложение (мобильный клиент, Postman, curl) может обращаться к `http://localhost:8000`.

Примеры:
```bash
curl -X POST http://localhost:8000/tick
curl http://localhost:8000/ticks
```

### Схема
- `api` (FastAPI) ↔ `db` (Postgres), плюс веб-интерфейс `adminer` для просмотра БД.
