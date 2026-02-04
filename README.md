# Radical Game Changer

Django-based website with a built-in admin panel and data collation for contact
and volunteer submissions.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
cd radical_game_changer
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Visit `http://127.0.0.1:8000` for the site and `http://127.0.0.1:8000/admin/` for
admin access.
