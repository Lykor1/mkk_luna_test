# Тестовое задание для MKK Luna

## Стек

- Python 3.13+
- FastAPI
- Pydantic
- SQLAlchemy
- Uvicorn
- Alembic
- Postgres 17
- Docker & Docker Compose

## Функционал

API предоставляет следующие возможности:

**Организации**:

- Получение информации об организации по ID;
- Поиск организаций по названию
- Список организаций в конкретном здании
- Список организаций по виду деятельности (с поддержкой иерархии)
- Поиск организаций в заданном радиусе от точки
- Поиск организаций в прямоугольной области

**Здания**:

- Информация о зданиях (адрес, координаты)
- Список всех зданий
- Поиск зданий по адресу

**Деятельности**:

- Древовидная структура видов деятельности
- Ограничение уровня вложенности (максимум 3 уровня)
- Поиск организаций по виду деятельности с учётом дочерних элементов

## Запуск проекта

**Предварительные требования**:

- Установить Docker и Docker Compose
- Git (для клонирования репозитория)

**Инструкция по развёртыванию**

1. Клонировать репозиторий

```bash
git clone https://github.com/Lykor1/mkk_luna_test.git
cd mkk_luna_test
```

2. Создать файл окружения по `.env_example`

```bash
cp .env.example .env
```

Необходимо отредактировать переменные окружения:

- `API_KEY` - API-ключ для авторизации
- `POSTGRES_USER` - имя пользователя PostgreSQL
- `POSTGRES_PASSWORD` - пароль пользователя PostgreSQL
- `POSTGRES_DB` - имя базы данных PostgreSQL
- `POSTGRES_DB_TEST` - имя тестовой базы данных PostgreSQL
- `PGADMIN_DEFAULT_EMAIL` - email для входа в pgAdmin
- `PGADMIN_DEFAULT_PASSWORD` - пароль для входа в pgAdmin

3. Создать тестовое окружение

```bash
python -m venv venv
# Linux/Mac
source venv/bin/activate

# Windows  
venv\Scripts\activate
```

4. Установить необходимые зависимости

```bash
pip install -r requirements.txt
```

5. Запустить проект с помощью `Make`

```bash
# Для запуска приложения
make app

# Для запуска приложения и тестовой БД
make all
```

6. Применить миграции

```bash
make migrate
```

7. Заполнить базу тестовыми данными

```bash
make seed-data
```

### Команды Make

- `make all` - запуск приложения и тестовой базы данных
- `make all-down` - остановка приложения и тестовой базы данных
- `make app` - запуск приложения
- `make app-down` - остановка приложения
- `make app-logs` - просмотр логов приложения во время его работы
- `make app-shell` - запуск терминала в контейнере приложения
- `make migrate` - применение миграций
- `make seed-data` - заполнение базы данных тестовыми данными
- `make test-up` - запуск тестовой базы данных
- `make test-down` - остановка тестовой базы данных
- `make test` - запуск тестов pytest
- `make test-verbose` - запуск тестов pytest c флагом `-v`
- `make test-verbose-s` - запуск тестов pytest c флагом `-v -s`
- `make test-service` - запуск тестов pytest для сервисного слоя
- `make test-repository` - запуск тестов pytest для репозитория
- `make test-api` - запуск тестов pytest для эндпоинтов