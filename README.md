# EasyRent | Backend API (Django REST Framework + PostgreSQL)

Standalone REST API backend for the **EasyRent** multi-category vehicle rental marketplace. Built with **Django 5.1**, **Django REST Framework**, **SimpleJWT**, **PostgreSQL**, **WhiteNoise**, and **Gunicorn**, ready for one-click deployment on **Render**.

---

## Tech Stack

- **Framework**: Django 5.1, Django REST Framework 3.15
- **Authentication**: `djangorestframework-simplejwt` (Bearer JWT tokens, custom email-based `User` model with `owner` / `client` roles)
- **Database**: PostgreSQL via **Neon Tech** (serverless, SSL + PgBouncer pooler ready) or local PostgreSQL (`psycopg2-binary`)
- **Filtering & Search**: `django-filter`, DRF `SearchFilter` & `OrderingFilter`
- **CORS & Static**: `django-cors-headers`, `whitenoise`
- **Production WSGI Server**: `gunicorn`

---

## Architecture & Data Model

```mermaid
erDiagram
    USER ||--o{ VEHICLE : "owns (role=owner)"
    USER ||--o{ BOOKING : "books (role=client)"
    CATEGORY ||--o{ VEHICLE : "classifies"
    VEHICLE ||--o{ BOOKING : "reserved_by"

    USER {
        int id PK
        string email UK
        string full_name
        string phone
        string role "owner | client"
    }

    CATEGORY {
        int id PK
        string name UK
        string slug UK
        text description
    }

    VEHICLE {
        int id PK
        int owner_id FK
        int category_id FK
        string title
        string make
        string model_name
        int year
        decimal daily_rate
        string location
        int seats
        string transmission
        string fuel_type
        string image_url
        boolean is_available
    }

    BOOKING {
        int id PK
        int vehicle_id FK
        int client_id FK
        date start_date
        date end_date
        decimal total_price
        string status "pending | confirmed | cancelled"
        text notes
    }
```

---

## Project Structure

```text
Backend/
├── manage.py                     # Django management CLI
├── requirements.txt              # Python production dependencies
├── render.yaml                   # Render Web Service + PostgreSQL Blueprint
├── build.sh                      # Render build script (install, collectstatic, migrate, seed)
├── Procfile                      # Gunicorn web start command
├── .env.example                  # Environment variables template
├── .gitignore                    # Python/Django git ignore rules
├── rental/                       # Project settings, root URLs, WSGI & ASGI entry points
├── core/
│   ├── models.py                 # Abstract TimeStampedModel
│   ├── permissions.py            # IsCarOwner, IsClient, IsVehicleOwnerOrReadOnly
│   └── management/commands/
│       └── seed_easyrent.py      # Idempotent seed command (categories, demo users & fleet)
├── users/                        # Custom email User model, Register, Login, JWT Refresh, Me
├── vehicles/                     # Category & Vehicle models, serializers, ViewSets & tests
├── bookings/                     # Booking model with overlap checks + row-level locking
└── api/                          # Root /api/ router & /api/health/ endpoint
```

---

## API Endpoints

| Method | Endpoint | Auth / Role | Description |
| --- | --- | --- | --- |
| `GET` | `/` or `/health/` or `/api/health/` | Public | Service health check |
| `POST` | `/api/auth/register/` | Public | Register Car Owner or Client |
| `POST` | `/api/auth/login/` | Public | Login & issue JWT `{ user, access, refresh }` |
| `POST` | `/api/auth/refresh/` | Public | Refresh access token |
| `GET` | `/api/auth/me/` | Bearer JWT | Current authenticated user profile |
| `GET` | `/api/categories/` | Public | List vehicle categories with counts |
| `GET` | `/api/vehicles/` | Public | List vehicles (`?category=`, `?owner=`, `?search=`, `?sort=`) |
| `GET` | `/api/vehicles/<id>/` | Public | Vehicle details + active `booked_dates` |
| `POST` | `/api/vehicles/` | Bearer (`owner`) | Create vehicle listing |
| `PATCH` | `/api/vehicles/<id>/` | Bearer (`owner`) | Update owned vehicle |
| `DELETE` | `/api/vehicles/<id>/` | Bearer (`owner`) | Delete owned vehicle |
| `GET` | `/api/bookings/` | Bearer | Client bookings / Owner incoming bookings |
| `POST` | `/api/bookings/` | Bearer (`client`) | Create booking (strict inclusive overlap rejection) |
| `PATCH` | `/api/bookings/<id>/status/` | Bearer | Cancel or confirm booking |

---

## Local Setup

```bash
python -m venv rental_env

# Windows (PowerShell)
.\rental_env\Scripts\Activate.ps1
# macOS / Linux
# source rental_env/bin/activate

pip install -r requirements.txt
cp .env.example .env
# Edit .env with your local PostgreSQL credentials and DJANGO_DEBUG=True

python manage.py makemigrations
python manage.py migrate
python manage.py seed_easyrent
python manage.py runserver 8000
```

Run tests:

```bash
python manage.py test
```

---

## Deploy on Render

1. Push this `Backend/` repository to GitHub (e.g. `easyrent-backend`).
2. On **[render.com](https://render.com)**:
   - Create a **PostgreSQL** database (`easyrent-db`) and copy its **Internal Database URL**.
   - Create a **Web Service** connected to `easyrent-backend`:
     - **Runtime**: `Python 3`
     - **Build Command**:
       ```bash
       pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py makemigrations --noinput && python manage.py migrate --noinput && python manage.py seed_easyrent
       ```
     - **Start Command**:
       ```bash
       gunicorn rental.wsgi:application --bind 0.0.0.0:$PORT --workers 2 --threads 4
       ```
     - **Health Check Path**: `/api/health/`
3. Set **Environment Variables** on Render:
   - `PYTHON_VERSION` = `3.12.7`
   - `DJANGO_DEBUG` = `False`
   - `DJANGO_SECRET_KEY` = *(strong random secret)*
   - `DJANGO_ALLOWED_HOSTS` = `<your-service>.onrender.com`
   - `DATABASE_URL` = *(Render PostgreSQL Internal Database URL)*
   - `CORS_ALLOWED_ORIGINS` = `https://<your-frontend>.vercel.app`
   - `CSRF_TRUSTED_ORIGINS` = `https://<your-service>.onrender.com`

### Seeded Demo Accounts

- **Car Owner**: `owner@easyrent.app` / `OwnerPass123!`
- **Client**: `client@easyrent.app` / `ClientPass123!`

