"""
WSGI config for zestech_project project.
Exposes both `application` and `app` for Vercel Python runtime compatibility.
"""

import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "zestech_project.settings")

application = get_wsgi_application()
app = application
