# myprojet

This repository contains a Django project. Quick notes to prepare for pushing to GitHub and running in production.

Required environment variables (recommended to set in CI / hosting platform):
- `DJANGO_SECRET_KEY` — secret key used by Django
- `DJANGO_DEBUG` — set to `False` in production
- `DJANGO_ALLOWED_HOSTS` — comma-separated allowed hosts (e.g. `example.com,www.example.com`)

Local development:

1. Create and activate a virtual environment
2. Install dependencies: `pip install -r requirements.txt`
3. (Optional) create a `.env` file and set local env vars
4. Run migrations: `python manage.py migrate`
5. Start dev server: `python manage.py runserver`

GitHub Actions CI is included to run tests on push/pull requests.
