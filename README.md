# Ruth Kebaso Portfolio

A Django portfolio website with responsive pages and content managed through Django Admin.

## Local setup

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/` for the portfolio and `/admin/` to manage the profile, projects, skills, education, certifications, work experience, and contact messages.

## Deployment

Configure `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=False`, and `DJANGO_ALLOWED_HOSTS` in the hosting provider's environment settings. Run `python manage.py migrate` and `python manage.py collectstatic --noinput`, then serve `config.wsgi` with Gunicorn. The SQLite database and uploaded media are intentionally excluded from Git; use persistent storage or a managed service for production data and uploads.
