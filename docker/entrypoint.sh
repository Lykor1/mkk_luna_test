#!/usr/bin/env sh

set -e

echo "Ожидание PostgreSQL..."
until pg_isready -h "db" -p 5432 -U "${POSTGRES_USER}" -d "${POSTGRES_DB}"; do
    sleep 1
done

echo "PostgreSQL готов. Применение миграций..."
alembic upgrade head

echo "Миграции применены успешно. Запуск FastAPI..."
exec "$@"