from django.contrib import admin
from app.Models.models import Livro
from django.utils.html import format_html

# Configurações básicas do Admin
admin.site.site_header = "Minha Livraria"

@admin.register(Livro)
class LivroAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'autor', 'preco')

    # Isso força o Django a carregar o seu CSS sempre que abrir a página de Livros
    class Media:
        css = {
            'all': ('admin_pastel/style.css',)
        }

# AQUI ESTÁ A CORREÇÃO:
# Usamos mark_safe em vez de format_html para o CSS puro
from django.utils.safestring import mark_safe

admin.site.index_title = mark_safe(
    '<style>'
    '   .main-header { background-color: #E0BBE4 !important; } ' # Lilás Pastel
    '   .brand-link { background-color: #957DAD !important; } ' # Roxo
    '   .btn-primary, .btn-success, .btn-info { background-color: #81D8D0 !important; border: none !important; color: #444 !important; } ' # Tiffany
    '   .nav-sidebar .nav-link.active { background-color: #D291BC !important; } ' # Rosa Pastel
    '   .card-primary.card-outline { border-top: 3px solid #81D8D0 !important; } '
    '   #jazzmin-sidebar-list .nav-link { color: #555 !important; } ' # Ajuste de cor do texto lateral
    '</style>Gerenciamento da Livraria'
)