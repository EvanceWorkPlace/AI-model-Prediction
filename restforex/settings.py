import os
from pathlib import Path
from dotenv import load_dotenv
import dj_database_url

load_dotenv()



CELERY_BROKER_URL = os.getenv(

    "CELERY_BROKER_URL",

    "redis://127.0.0.1:6379/1"

)


CELERY_RESULT_BACKEND = os.getenv(

    "CELERY_RESULT_BACKEND",

    "redis://127.0.0.1:6379/2"

)


CELERY_ACCEPT_CONTENT = [

    "json"

]


CELERY_TASK_SERIALIZER = "json"


CELERY_RESULT_SERIALIZER = "json"


CELERY_TIMEZONE = "Africa/Johannesburg"


TWELVE_DATA_API_KEY = os.getenv("TWELVE_DATA_API_KEY")



# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!
# SECRET_KEY = 'SECRET_KEY'
SECRET_KEY = os.getenv("DJANGO_SECRET_KEY", "django-insecure-default-key")

# SECURITY WARNING: don't run with debug turned on in production!
# DEBUG = True
DEBUG = os.getenv("DEBUG", "True").lower() in ["true", "1", "yes"]
ALLOWED_HOSTS = ["localhost", "127.0.0.1"]

# CORS_ALLOWED_ORIGINS = [
#     "http://localhost:3000, ],
# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    'rest_framework',
    'corsheaders',
    'apps.ml_engine',
    'apps.authentication',
    'apps.market',
    'apps.indicator',
    'apps.patterns',
    'apps.news',
    'apps.agents',
    'apps.ai_agent',
    'apps.validation',
    'apps.dashboard',
    "django_celery_beat",
    'whitenoise.runserver_nostatic',
    


     # Third party
 
    "channels",

    # Local
    "apps.market_data",

]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    'corsheaders.middleware.CorsMiddleware',

]

ROOT_URLCONF = 'restforex.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'restforex.wsgi.application'

ASGI_APPLICATION = (

    "config.asgi.application"

)

CHANNEL_LAYERS = {

    "default": {

        "BACKEND":

            "channels.layers."
            "InMemoryChannelLayer",

    },

}

# CHANNEL_LAYERS = {

#     "default": {

#         "BACKEND":

#             "channels_redis."
#             "core.RedisChannelLayer",

#         "CONFIG": {

#             "hosts": [

#                 (
#                     "redis://127.0.0.1:6379"

#                 )

#             ],

#         },

#     },

# }


OPENAI_API_KEY = os.getenv(
    "OPENAI_API_KEY"
)
# Database
# https://docs.djangoproject.com/en/5.2/ref/settings/#databases

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
# DATABASES = {
#     "default": dj_database_url.config(
#         default=os.getenv("DATABASE_URL1"),
#         conn_max_age=600,
#         ssl_require=True
#     )
# }


# Password validation
# https://docs.djangoproject.com/en/5.2/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]
# Remove the old STATICFILES_STORAGE line and use this instead:
STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
    },
}

# Internationalization
# https://docs.djangoproject.com/en/5.2/topics/i18n/

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_TZ = True




# -------------------------------
# STATIC & MEDIA FILES
# -------------------------------
STATIC_URL = "/static/"
# STATICFILES_DIRS = [BASE_DIR / "static"]
# STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static')]
STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static')]

STATIC_ROOT = os.path.join(BASE_DIR, "staticfiles")
STATICFILES_STORAGE = "whitenoise.storage.CompressedManifestStaticFilesStorage"

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
