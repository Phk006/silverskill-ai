import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")
os.environ.setdefault("DEBUG", "0")
os.environ.setdefault("SQLITE_PATH", "/tmp/silverskill.sqlite3")

import django
from django.core.management import call_command
from django.core.wsgi import get_wsgi_application


def prepare_database():
    try:
        call_command("migrate", interactive=False, verbosity=0)
        call_command("seed_demo", verbosity=0)
    except Exception:
        pass


django.setup()
prepare_database()
app = get_wsgi_application()
application = app
