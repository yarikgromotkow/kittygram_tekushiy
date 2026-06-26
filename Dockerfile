FROM python:3.10

WORKDIR /app

RUN pip install --no-cache-dir gunicorn==21.2.0

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["sh", "-c", "python manage.py migrate && python manage.py collectstatic --noinput && gunicorn --bind 0.0.0.0:8000 kittygram.wsgi"]
