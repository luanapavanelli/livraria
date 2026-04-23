from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('livros/', include('livraria.urls')), # Conecta com o seu urls.py da livraria
]