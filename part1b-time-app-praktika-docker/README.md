
# Docker-обёртка для `time-app-praktika` (API + Frontend + MySQL + Adminer)

## Старт
```bash
docker compose up -d --build
```
- Frontend: http://localhost:8088
- API: http://localhost:5555
- Adminer: http://localhost:8081 (System: MySQL, Server: mysql, User: root, Pass: password, DB: time_db)

### Почему порт 5555?
Фронтенд дергает API по `http://localhost:5555`. В `docker-compose.yml` порт контейнера API (5000) проброшен на хост как 5555.

### Примечания
- MySQL проброшен на `localhost:3307`, чтобы не конфликтовать с установленным локально сервером.
- При первом запуске таблица `times` создаётся автоматически (см. `api/src/utils/mysqlPool.mjs`).
