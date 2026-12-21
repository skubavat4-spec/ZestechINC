# Zestech Inc — Modern Django Website

Modernized Python/Django website for **Zestech Inc (Initiative by Jayy Parmar)**, configured for local development and Vercel deployment.

## How to Add / Replace the 4 Team Photos (Home Section)

The Home page **Meet The Team** section displays 4 team members with 4 photos:
1. `static/images/team/team-1.png` — Jayy Parmar (Founder & Owner)
2. `static/images/team/team-2.png` — Harsh Mehta (Lead Software Architect)
3. `static/images/team/team-3.png` — Vishvjeet Sinh (Senior Programmer)
4. `static/images/team/team-4.png` — Vipul Shingala (Digital Marketing Lead)

Simply replace those 4 image files in `static/images/team/` with your real photos (keeping the same filenames `team-1.png`..`team-4.png`, or update `static_photo` / upload via `/admin/`).

## Local Development

```powershell
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py seed_data
.\.venv\Scripts\python.exe manage.py runserver
```

## Deploy to Vercel

1. Push this repository to GitHub (`https://github.com/skubavat4-spec`).
2. Import the repository in Vercel (`https://vercel.com/skubavat`).
3. Set environment variable `DJANGO_SECRET_KEY` (optional `DEBUG=False`).
4. Deploy — `vercel.json` and `build.sh` handle Python WSGI + WhiteNoise static files automatically.
