
SECRET_KEY='dev'
DEBUG=True
ALLOWED_HOSTS=['*']

INSTALLED_APPS=[
 'django.contrib.admin','django.contrib.auth','django.contrib.contenttypes',
 'django.contrib.sessions','django.contrib.messages','django.contrib.staticfiles',
 'rest_framework','kasir'
]

REST_FRAMEWORK={
 'DEFAULT_AUTHENTICATION_CLASSES':(
   'rest_framework_simplejwt.authentication.JWTAuthentication',
 )
}

DATABASES={'default':{
 'ENGINE':'django.db.backends.mysql',
 'NAME':'kasir_db','USER':'root','PASSWORD':'','HOST':'localhost','PORT':'3306'
}}

MIDDLEWARE=[
 'django.middleware.security.SecurityMiddleware',
 'django.contrib.sessions.middleware.SessionMiddleware',
 'django.middleware.common.CommonMiddleware',
 'django.middleware.csrf.CsrfViewMiddleware',
 'django.contrib.auth.middleware.AuthenticationMiddleware',
 'django.contrib.messages.middleware.MessageMiddleware'
]

ROOT_URLCONF='kasir_backend.urls'
STATIC_URL='static/'
