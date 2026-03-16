DC = docker compose
EXEC = docker exec -it
LOGS = docker logs
ENV = --env-file .env
FILE = docker/docker-compose.yml
TEST_FILE = docker/docker-compose.test.yml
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

.PHONY: test-up
test-up:
	${DC} -f ${TEST_FILE} ${ENV} up -d

.PHONY: test
test:
	pytest

.PHONY: test-verbose
test-verbose:
	pytest -v

.PHONY: test-service
test-service:
	pytest -m service -v

.PHONY: test-repository
test-repository:
	pytest -m repository -v

.PHONY: test-api
test-api:
	pytest -m api -v

.PHONY: test-verbose-s
test-verbose-s:
	pytest -v -s

.PHONY: test-down
test-down:
	${DC} -f ${TEST_FILE} down -v

.PHONY: all
all:
	${MAKE} app
	${MAKE} test-up

.PHONY: all-down
all-down:
	${MAKE} app-down
	${MAKE} test-down
