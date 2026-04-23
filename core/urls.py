from django.contrib import admin
from django.urls import path, include # Não esqueça do 'include'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('livros/', include('livraria.urls')), # Isso conecta com a sua livraria
]