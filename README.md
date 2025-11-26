# QA Service API

API сервис для вопросов и ответов на FastAPI и PostgreSQL.

## Функциональность

- Создание, получение и удаление вопросов
- Добавление ответов к вопросам
- Каскадное удаление вопросов с ответами
- Валидация данных
- Логирование операций

## Технологии

- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- Docker & Docker Compose
- Pytest

## Запуск проекта

### Требования
- Docker
- Docker Compose

### Быстрый запуск

```bash
# Клонирование репозитория
git clone <repository-url>
cd qa_service

# Запуск сервисов
docker-compose up --build
```
Приложение будет доступно по адресу: http://localhost:8000

## Документация API
После запуска доступна автоматическая документация:

- Swagger UI: http://localhost:8000/docs

- ReDoc: http://localhost:8000/redoc

## API Endpoints
### Вопросы
- `GET /questions/` - список вопросов

- `POST /questions/`- создать вопрос

- `GET /questions/{id}` - получить вопрос с ответами

- `DELETE /questions/{id}` - удалить вопрос

### Ответы
- `POST /answers/questions/{id}/answers/` - добавить ответ

- `GET /answers/{id}` - получить ответ

- `DELETE /answers/{id}` - удалить ответ

## Тестирование

```bash
# Запуск тестов
pytest

# Запуск тестов с покрытием
pytest --cov=app tests/
```

Миграции
Таблицы создаются автоматически при запуске приложения.

text

## 🎯 Финальные команды для запуска:

```bash
# Создаем виртуальное окружение (опционально)
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Устанавливаем зависимости
pip install -r requirements.txt

# Запускаем тесты
pytest

# Запускаем через Docker
docker-compose up --build
```