# Learning Log

This project follows the video series' Django Learning Log structure: users own topics, topics contain entries, and users can add and edit their own learning notes.

## Local run

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/`. Register, add a topic, then add entries.

## Render

Push the repository to GitHub, create a Render Blueprint from it, and Render will read `render.yaml`, create PostgreSQL, run migrations, collect static files, and start Gunicorn.
