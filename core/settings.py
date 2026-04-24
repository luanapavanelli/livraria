from pathlib import Path

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-%orpfuglnq&i$@250n#!1i#4d2o)47^ogs=5nk!m7wnid(pbq%'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

ALLOWED_HOSTS = []

# Application definition

INSTALLED_APPS = [
    'jazzmin',  # Jazzmin sempre antes do admin
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'livraria', 
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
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
        'DIRS': [BASE_DIR / 'livraria'], # Aponta para onde está seu HTML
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

WSGI_APPLICATION = 'core.wsgi.application'

# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Internationalization
LANGUAGE_CODE = 'pt-br' # Mudado para Português
TIME_ZONE = 'America/Sao_Paulo'
USE_I18N = True
USE_TZ = True

# Static files
STATIC_URL = 'static/'

# --- CONFIGURAÇÕES DO JAZZMIN (Visual Aesthetic / Pastel) ---

JAZZMIN_SETTINGS = {
    "site_title": "Livraria Luana",
    "site_header": "Livraria Luana",
    "site_brand": "Livraria da Luana",
    "welcome_sign": "Bem-vinda, Luana!",
    "copyright": "Luana Pavanelli",
    
    # Esconde Groups e Users para ficar mais limpo
    "hide_models": ["auth.group", "auth.user"],
    
    "icons": {
        "livraria.Livro": "fas fa-book",
    },
}

JAZZMIN_UI_SETTINGS = {
    "navbar_small_text": False,
    "footer_small_text": False,
    "body_small_text": False,
    "brand_small_text": False,
    
    "navbar": "navbar-light", # Estilo claro para combinar com pastéis
    "theme": "materia",       # Bordas arredondadas e suaves
    
    # Cores base do tema (Lilás e Tiffany)
    "accent": "accent-primary",
    "navbar_fixed": True,
    "layout_boxed": False,
    "footer_fixed": False,
    "sidebar_fixed": True,
}

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# No final do seu core/settings.py
STATIC_URL = 'static/'

# ESTA LINHA É A MAIS IMPORTANTE:
STATICFILES_DIRS = [BASE_DIR / 'static']

JAZZMIN_UI_SETTINGS = {
    "theme": "default",  # Use o default para não ter conflito de cores
    "dark_mode_theme": None,
    "navbar_fixed": True,
    "sidebar_fixed": True,
    "custom_css": "admin_pastel/style.css", # O caminho deve ser relativo a STATIC_URL
}

# Verifique se o STATIC_ROOT está definido (isso ajuda o collectstatic)
STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [BASE_DIR / 'static']