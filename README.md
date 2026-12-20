# FastAPI DevOps Service

Минимальный сервис на FastAPI с контейнеризацией в Docker, healthcheck и CI-пайплайном на GitHub Actions.

## Эндпоинты

- `GET /` — проверка работы сервиса (`{"message": "Service is running"}`)
- `GET /health` — проверка состояния сервиса для Docker healthcheck (`{"status": "ok"}`)

## Запуск в Docker

```bash
docker build -t fastapi-service .
docker run -d --name fastapi-local -p 8000:8000 fastapi-service
```

Проверка:
```bash
curl http://127.0.0.1:8000/
curl http://127.0.0.1:8000/health
```

Остановка и удаление контейнера:
```bash
docker rm -f fastapi-local
```

## CI (GitHub Actions)

Workflow `.github/workflows/ci.yml` автоматически запускается при `push` в `main`/`master` и на `pull_request`:
1. Собирает Docker-образ.
2. Запускает контейнер и проверяет ответы `GET /health` и `GET /`.
3. Удаляет тестовый контейнер после завершения проверки.
