from django.urls import path
from livraria import views

urlpatterns = [
    path('', views.lista_livros, name='lista_livros'),
]