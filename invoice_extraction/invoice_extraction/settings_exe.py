from invoice_extraction.settings import *
import sys
from pathlib import Path

if getattr(sys, 'frozen', False):
    BASE_DIR = Path(sys.executable).parent

    DATABASES['default']['NAME'] = str(BASE_DIR / 'db.sqlite3')

    STATIC_ROOT = BASE_DIR / "staticfiles"

# Optional safety for DRF
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [],
}