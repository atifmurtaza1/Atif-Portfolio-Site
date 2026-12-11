# Atif Murtaza - Django Portfolio

A clean, responsive developer portfolio built with Python, Django, Bootstrap 5 and Font Awesome.
All content (projects, skills, education, experience, resume PDF, personal info, social links)
is managed from the admin dashboard, so you never need to edit HTML.

## Quick start

```bash
# 1. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Create your settings file
cp .env.example .env              # Windows: copy .env.example .env
# Open .env and set DJANGO_SECRET_KEY (see the comment in the file)

# 4. Create the database tables
python manage.py makemigrations core projects resume contact
python manage.py migrate

# 5. Load sample content (optional but recommended)
python manage.py seed_data

# 6. Create YOUR real administrator account (choose a strong password)
python manage.py createsuperuser

# 7. Run the site
python manage.py runserver
```

Open http://127.0.0.1:8000/ and log in to the dashboard at http://127.0.0.1:8000/management-portal/

> The `makemigrations` step is needed once because migration files are generated from the models.
> Commit the generated `migrations/` files to Git afterwards.

## URLs

| URL | Purpose |
|---|---|
| `/` | Home |
| `/about/` | About |
| `/projects/` and `/projects/<slug>/` | Project list and detail pages |
| `/resume/` | Resume preview, `/resume/download/` downloads the PDF |
| `/contact/` | Contact form |
| `/management-portal/` | **Real** admin dashboard (Django auth) |
| `/admin-panel/` | **Decoy** login page. Never logs anyone in |

## Managing content

Log in at `/management-portal/` and use:

- **Personal information**: name, headline, intro, biography, photo, email (one record).
- **Projects**: title, screenshot, descriptions, technologies (comma separated), GitHub and live links. Tick *Featured* to show a project on the home page.
- **Skills / Education / Experience**: add entries and use the *order* number to sort them.
- **Resumes**: upload a new PDF. The newest *active* resume is used for every download button.
- **Social links**: GitHub, LinkedIn, etc. They appear in the footer, home page and contact page.
- **Contact messages**: read-only inbox for submitted messages, with mark read/unread actions.

## Security notes

- **Real admin** uses Django authentication with PBKDF2 password hashing. No credentials are hard-coded; the account is created with `createsuperuser`. Failed login attempts are rate limited (10 POSTs per 15 minutes per IP).
- **Decoy page** (`/admin-panel/`): always answers "Invalid credentials. Access denied.", even for `admin` / `admin`. It never reads or stores the submitted values, never calls Django's authentication, and is rate limited (5 attempts per 5 minutes per IP). It logs the IP address only.
- **Contact form**: CSRF protection, server-side validation, a hidden honeypot field, a signed minimum-fill-time check, and a limit of 5 messages per hour per IP.
- **Uploads**: random file names, extension checks, size limits, PDF signature check, and image validation through Pillow.
- **Settings**: secrets come from `.env`. With `DJANGO_DEBUG=False` the project enables HTTPS redirect, secure cookies, HSTS and refuses to start without a secret key.
- Rate limit counters use Django's in-memory cache. If you run several worker processes, switch `CACHES` to Redis or Memcached.

## Deploying (short checklist)

1. Set `DJANGO_DEBUG=False`, a long random `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS=yourdomain.com` and `DJANGO_CSRF_TRUSTED_ORIGINS=https://yourdomain.com` in the server environment.
2. Run `python manage.py collectstatic` (WhiteNoise serves static files).
3. Serve the `media/` folder (uploads) with your web server, for example Nginx. Django only serves it when `DEBUG=True`.
4. Run with Gunicorn (or similar) behind HTTPS. If you use a proxy, make sure it passes `X-Forwarded-Proto`.

## Project structure

```
manage.py
portfolio/      settings.py, urls.py (project configuration)
core/           Profile, Skill, Education, Experience, SocialLink; Home, About, decoy login; seed_data command
projects/       Project model, list and detail pages
resume/         Resume (PDF) model, resume page and download
contact/        ContactMessage model, form with spam protection
templates/      base.html, navbar.html, footer.html + one folder per app
static/         css/style.css, js/main.js
media/          uploaded files (created at runtime)
```

## Extending it

- New page section: add a model, register it in the app's `admin.py`, query it in a view, render it in a template.
- Colors and fonts live in the `:root` block at the top of `static/css/style.css`.
- Replace the placeholder text from `seed_data` with your own details in the admin dashboard.
