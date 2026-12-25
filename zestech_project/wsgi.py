"""
WSGI config for zestech_project project.
Exposes both `application` and `app` for Vercel Python runtime compatibility.
"""

import os
from pathlib import Path
from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "zestech_project.settings")

application = get_wsgi_application()

# On Vercel serverless, ensure /tmp/db.sqlite3 is migrated & seeded if db.sqlite3 wasn't bundled
if os.environ.get("VERCEL") and not Path("/tmp/db.sqlite3").exists():
    try:
        from django.core.management import call_command
        call_command("migrate", "--no-input", verbosity=0)
        call_command("seed_data", verbosity=0)
    except Exception:
        pass

app = application
