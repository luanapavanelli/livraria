from django.shortcuts import render
from livraria.models import Livro # Isso aqui só funciona se o Passo 1 estiver salvo!

def lista_livros(request):
    livros = Livro.objects.all()
    return render(request, 'lista_livros.html')
