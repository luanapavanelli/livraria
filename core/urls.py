from django.contrib import admin
from django.urls import path, include
from livraria.views import lista_livros # Importe sua view aqui

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', lista_livros, name='lista_livros'), # O caminho vazio '' faz ser a página inicial
    path('livros/', include('livraria.urls')), # Mantém esse se quiser
]