import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent.parent.parent / '.env')

from .base import *

DEBUG = True

ALLOWED_HOSTS = [
    "", #ip
    "localhost",
    "127.0.0.1",
]

# Local Database

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.environ.get('DB_NAME'),
        'USER': os.environ.get('DB_USER'),
        'PASSWORD': os.environ.get('DB_PASSWORD'),
        'HOST': os.environ.get('DB_HOST'),
        'PORT': os.environ.get('DB_PORT'),
    }
}

# Local Email Backend 
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"