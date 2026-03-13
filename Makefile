DC = docker compose
EXEC = docker exec -it
LOGS = docker logs
ENV = --env-file .env
FILE = docker/docker-compose.yml
APP_CONTAINER = fastapi_app

.PHONY: app
app:
	${DC} -f ${FILE} ${ENV} up --build -d

.PHONY: app-down
app-down:
	${DC} -f ${FILE} down

.PHONY: app-logs
app-logs:
	${LOGS} -f ${APP_CONTAINER}

.PHONY: app-shell
app-shell:
	${EXEC} ${APP_CONTAINER} bash

.PHONY: migrate
migrate:
	${EXEC} ${APP_CONTAINER} alembic upgrade head

.PHONY: seed-data
seed-data:
	${EXEC} ${APP_CONTAINER} python -m app.scripts.seed_data