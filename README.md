# fullstack_developer_capstone - Full Stack Application Development Capstone (Cars Dealership)

Project name: **fullstack_developer_capstone** (Full Stack Application Development Capstone).

A full-stack web application for Best Cars, a national car dealership network.
Users can browse dealerships by state, read dealer reviews, and logged-in users
can post reviews (with sentiment analysis).

## Architecture

| Layer | Technology |
| --- | --- |
| Front end | React (CRA), Bootstrap, React Router |
| Web app | Django (BEST Cars views, session auth, REST proxy) |
| Dealer/review API | Node.js + Express |
| Database | MongoDB (Mongoose models for dealers, reviews, inventory) |
| Microservice | Flask + NLTK VADER sentiment analyzer |
| Deployment | Docker (multi-stage), Kubernetes manifests, IBM Code Engine |

## Repository layout

```
server/
  djangoproj/          Django project (settings, urls)
  djangoapp/           Django app: models, views, urls, restapis, populate, admin
    microservices/     Flask sentiment analyzer
  frontend/            React application (Home, About, Contact, Login, Register, Dealers)
    static/            Static design pages (Home.html, About.html, Contact.html)
  database/            Node.js/Express + MongoDB API
  k8s/                 Kubernetes Deployment and Service manifests
  submission/          Final project artifacts (cURL outputs, screenshots, evidence)
  Dockerfile           Multi-stage build (React build + Django/gunicorn)
  docker-compose.yml   Local stack (Django, Express, MongoDB, sentiment, mongo-express)
  deployment.yml       Combined Kubernetes manifests
```

## Running locally

```bash
# 1. Mongo
mongod --dbpath ./data --port 27017

# 2. Backend API
cd server/database && npm install && MONGO_URL=mongodb://127.0.0.1:27017 node app.js

# 3. Sentiment microservice
cd server/djangoapp/microservices && pip install -r requirements.txt && python app.py

# 4. Django + React
cd server
pip install -r requirements.txt
python manage.py migrate
python manage.py shell -c "from djangoapp.populate import initiate; initiate()"
cd frontend && npm install && npm run build && cd ..
python manage.py runserver 8000
```

Or run the whole stack with Docker Compose:

```bash
cd server && docker compose up --build
```

## Admin

Create a superuser with `python manage.py createsuperuser` and open `/admin/`.

## CI/CD

GitHub Actions workflow `.github/workflows/ci.yml`: lint (flake8) + Django checks,
Docker image build, and a Kubernetes deploy job gated on a configured
`KUBECONFIG` secret.
