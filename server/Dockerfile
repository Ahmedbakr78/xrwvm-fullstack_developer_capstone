# ---------- Stage 1: build the React front end ----------
FROM node:18-alpine AS frontend
WORKDIR /app
COPY frontend/package*.json ./
RUN npm install --no-audit --no-fund
COPY frontend/ ./
RUN CI=false npm run build

# ---------- Stage 2: Django application ----------
FROM python:3.11-slim
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1
WORKDIR /djangoapp

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
COPY --from=frontend /app/build ./frontend/build

EXPOSE 8000

# migrate + seed on startup, then serve with gunicorn
CMD sh -c "python manage.py migrate --noinput && \
    python manage.py shell -c 'from djangoapp.populate import initiate; initiate()' && \
    gunicorn --bind 0.0.0.0:8000 --workers 2 djangoproj.wsgi:application"
