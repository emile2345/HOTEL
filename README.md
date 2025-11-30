# Hotel Manager - Minimal Django Starter

This is a minimal, ready-to-run Django project that implements a simple hotel management app (`hotel`).
It includes:
- Rooms, RoomTypes, Guests, Reservations, Payments models
- Admin registration
- Simple templates for viewing room types and creating a reservation
- Django REST Framework serializers and simple API views
- Docker + docker-compose (optional)
- Requirements.txt

**How to run locally (without Docker)**

1. Create a virtualenv and install dependencies:
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

2. Apply migrations and create superuser:
```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

3. Access the site at http://127.0.0.1:8000/ and the admin at /admin.

**Docker (optional)**

```bash
docker-compose up --build
```

