from .base import *

DEBUG = True

ALLOWED_HOSTS = [
    "10.71.222.149", #ip
    "localhost",
    "127.0.0.1",
]

# Local Database

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.environ.get('DB_NAME', 'market_lens'),
        'USER': os.environ.get('DB_USER', 'postgres'),
        'PASSWORD': os.environ.get('DB_PASSWORD', '202020'),
        'HOST': os.environ.get('DB_HOST', 'localhost'),
        # 'HOST': os.environ.get('DB_HOST', 'db'),
        'PORT': os.environ.get('DB_PORT', '5432'),
    }
}

# Local Email Backend 
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"