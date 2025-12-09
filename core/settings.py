# backend/core/settings.py
"""
Django settings for core project.
"""
import os
from pathlib import Path
import dj_database_url # 💡 REQUIRED for connecting to Render's PostgreSQL database

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/5.0/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-k%q&w&r#1*62(r6g!6!s679i!c$q&!j13m7t*^$y^$8j4s^=t&' # NOTE: Replace with a strong key in production

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = False # 🚀 Set to False for production on Render

# Allows access from any IP/host for development testing
ALLOWED_HOSTS = ['*'] # 🚀 Recommended to set to your Render domain after deployment


# Application definition

INSTALLED_APPS = [
    # Django defaults
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Third-party apps (REQUIRED FOR API)
    'corsheaders',                  # NEW: Handles cross-origin requests from React Native
    'rest_framework',               # NEW: Django REST Framework
    'rest_framework.authtoken',     # CRITICAL: For Token-based Authentication

    # Local apps
    'service_app',                  # NEW: Your application
]

MIDDLEWARE = [
    # NEW: CORS Middleware must be placed very high
    'corsheaders.middleware.CorsMiddleware', 
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware', # 🚀 For serving static files in production
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'core.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'core.wsgi.application'


# Database
# https://docs.djangoproject.com/en/5.0/ref/settings/#databases
# 🚀 RENDER DEPLOYMENT FIX: Configure for PostgreSQL using DATABASE_URL environment variable
DATABASES = {
    'default': dj_database_url.config(
        # Uses DATABASE_URL from Render environment, falls back to SQLite locally
        default=os.environ.get('DATABASE_URL', 'sqlite:///{}'.format(BASE_DIR / 'db.sqlite3')),
        conn_max_age=600 # Optional: connection pooling
    )
}


# Password validation
# https://docs.djangoproject.com/en/5.0/ref/settings/#auth-password-validators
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


# Internationalization
# https://docs.djangoproject.com/en/5.0/topics/i18n/
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Manila' 
USE_I18N = True
USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.0/howto/static-files/
STATIC_URL = 'static/'

# 🚀 RENDER DEPLOYMENT FIX: Directory where static files will be collected
STATIC_ROOT = BASE_DIR / 'staticfiles'

# 🚀 RENDER DEPLOYMENT FIX: Use WhiteNoise for serving static files efficiently
STORAGES = {
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
    },
}

# Default primary key field type
# https://docs.djangoproject.com/en/5.0/ref/settings/#default-auto-field
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# --------------------------
# API & CORS CONFIGURATION (UPDATED)
# --------------------------

# 1. CORS Configuration: Switching from ALLOW_ALL to specific origins for security.
# Note: React Native runs on port 8081 by default.
CORS_ALLOWED_ORIGINS = [
    # 💡 These are for local development. For Render, you must add your public Expo Snack/Frontend URL here.
    "http://192.168.10.241:8081", # Your current local IP
    "http://localhost:8081", 
    "http://127.0.0.1:8081", 
    "http://10.0.2.2:8081", # Android emulator localhost
    # 🚀 Add your deployed frontend URL here, e.g.: "https://snack.expo.dev/@username/project-slug"
]
CORS_ALLOW_CREDENTIALS = True # Allows cookies/authentication headers

# 2. REST Framework Configuration: Setting Token Authentication as the default.
REST_FRAMEWORK = {
    # Define Authentication: Requires a valid token for secure views (like creating posts)
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.TokenAuthentication',
    ],
    # Define Permissions: By default, allow anyone to access (Login/Signup endpoints)
    # Secure views must override this (e.g., IsAuthenticated for post creation)
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.AllowAny',
    ]
}