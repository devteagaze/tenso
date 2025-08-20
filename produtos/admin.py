from django.contrib import admin
from django.utils.html import format_html
from .models import Categoria, Produto

# ================= PRODUTO =================
@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = (
        'nome',
        'categoria_nome',
        'preco',
        'estoque',
        'promocao',
        'imagem_preview',
        'data_criacao',
    )
    list_filter = ('categoria', 'promocao', 'data_criacao')
    search_fields = ('nome', 'categoria__nome')
    readonly_fields = ('imagem_preview',)  # Apenas visualização da imagem

    # Mostrar nome da categoria
    def categoria_nome(self, obj):
        return obj.categoria.nome
    categoria_nome.short_description = 'Categoria'

    # Preview da imagem
    def imagem_preview(self, obj):
        if obj.imagem:
            return format_html(
                '<img src="{}" style="max-height:50px; border-radius:5px;" />',
                obj.imagem.url
            )
        return "-"
    imagem_preview.short_description = "Imagem"

# ================= CATEGORIA =================
@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nome',)
    search_fields = ('nome',)
