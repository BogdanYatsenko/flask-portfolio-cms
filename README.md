# Flask Portfolio CMS

Minimal, production-ready **Flask Portfolio CMS** with:
- Admin dashboard to add/edit projects (title, description, tags, URL, cover image)
- Public site with **light/dark** theme switch
- Contact form that saves messages and (optionally) emails you
- SQLite by default, PostgreSQL-ready (Docker compose included)

**Stack:** Flask · SQLAlchemy · WTForms · Flask-Login · Flask-Migrate

## Quick start (local)
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env

# first run will auto-create DB and admin (from .env ADMIN_*)
python run.py
# open http://localhost:8000
```

Admin login is created from `.env`: `ADMIN_EMAIL` / `ADMIN_PASSWORD`.

## Docker
```bash
docker compose up --build
# web: http://localhost:8000
```

## Features
- Projects CRUD (title, slug, short, long description, external link, tags, cover image)
- Media uploads to `app/static/uploads`
- Theme toggle persisted in `localStorage`
- Contact form stored in DB; optional email via SMTP
- Simple SEO: per-project meta tags
- Database migrations included

## CLI helpers
```bash
flask create-admin you@mail.com yourpassword
flask db upgrade
```

## Env vars
- `DATABASE_URL` — e.g. `postgresql+psycopg2://user:pass@db:5432/portfolio`
- `FLASK_SECRET_KEY` — strong secret
- `ADMIN_EMAIL`, `ADMIN_PASSWORD` — initial admin seed
- `MAIL_*` — optional SMTP settings

## License
MIT © 2025 Bogdan Yatsenko

📦 About the migration This repository was migrated as part of my Portfolio Refresh. Originally developed locally; during migration I added README, .env.example, Docker/CI, and minor improvements.