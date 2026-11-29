# Restaurant Menu (Django)

A restaurant menu web app built with Django. Staff manage dishes from the Django admin; guests browse the menu grouped by section (Starters, Salads, Main Dishes, Desserts) and open any dish for its details. A small helper script generates a QR code that links to the menu, ready to print for tables.

## Features

- **Menu management** in the Django admin: name, description, price, section and availability, plus filtering and search
- **Public menu page** showing only available dishes, grouped by section with prices
- **Dish detail page** with description, price and section
- **QR code generator** (`qr.py`) that turns the menu URL into a printable PNG
- **Environment-based settings**: secret key, debug mode and allowed hosts come from environment variables
- **Tests** for the menu, detail and availability behaviour

## Tech stack

Python · Django 5.2 · SQLite · Bootstrap 5 · qrcode

## Project structure

```
mysite/              # project settings and root URLs
restaurant_menu/     # menu app: models, views, admin, templates, tests
qr.py                # QR code generator for the menu URL
```

## Getting started

```bash
git clone https://github.com/MajdEdlbi/django-ordering.git
cd django-ordering
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/ for the menu and http://127.0.0.1:8000/admin/ to add dishes.

Generate a QR code for the menu:

```bash
python qr.py http://127.0.0.1:8000/ --out menu-qr.png
```

## Configuration

| Variable | Default | Purpose |
|---|---|---|
| `DJANGO_SECRET_KEY` | dev-only key | Required when debug is off |
| `DJANGO_DEBUG` | `True` | Set to `False` in production |
| `DJANGO_ALLOWED_HOSTS` | `localhost,127.0.0.1` | Comma-separated host names |

See `.env.example`.

## Running tests

```bash
python manage.py test
```
