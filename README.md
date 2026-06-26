# Kittygram — REST API для управления котиками

Бэкенд на Django REST Framework: профили котиков, достижения, аутентификация по
токену (Djoser + Authtoken), права доступа, пагинация, фильтрация/поиск/сортировка,
документация Swagger/ReDoc и развёртывание в Docker.

## Стек
- Python 3.10+, Django 3.2, Django REST Framework 3.14
- Djoser + Authtoken — регистрация и аутентификация по токену
- django-filter — фильтрация/поиск/сортировка
- drf-yasg — Swagger UI и ReDoc
- PostgreSQL (Docker) / SQLite (локально), Gunicorn + Nginx (Docker)

## Локальный запуск (SQLite)
```bash
git clone <ваш-репозиторий> && cd kittygram
python3 -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python load_test_data.py        # тестовые данные (testuser / testpass123)
python manage.py runserver
```
API: http://127.0.0.1:8000/api/ · Swagger: /swagger/ · ReDoc: /redoc/ · Admin: /admin/

## Запуск в Docker (PostgreSQL + Gunicorn + Nginx)
```bash
cp .env.example .env            # заполнить значения
docker compose up -d --build
docker compose exec backend python manage.py createsuperuser
```
Приложение: http://localhost:8000/

## Основные эндпоинты
| URL | Метод | Описание |
|-----|-------|----------|
| /api/cats/ | GET/POST | Список / создание котиков |
| /api/cats/{id}/ | GET/PUT/PATCH/DELETE | Операции с котиком |
| /api/cats/recent-white-cats/ | GET | 5 последних белых котиков |
| /api/achievements/ | GET/POST | Достижения |
| /api/auth/users/ | POST | Регистрация |
| /api/auth/token/login/ | POST | Получить токен |
| /swagger/ , /redoc/ | GET | Документация |
