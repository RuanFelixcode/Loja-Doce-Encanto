from django.contrib import admin
from .models import Produto, Categoria


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    search_fields = ("nome_produto",)


admin.site.register(Categoria)