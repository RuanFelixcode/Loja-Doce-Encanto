from django.contrib import admin
from .models import ItemProduto, Pedido


class ItemProdutoInline(admin.TabularInline):
    model = ItemProduto
    extra = 1
    fields = ("produto", "quantidade", "preco")
    autocomplete_fields = ["produto"]


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ("id", "cliente", "status", "pedido_criado_em", "total")
    list_filter = ("status", "pedido_criado_em")
    fields = ("cliente", "status")
    search_fields = ("id",)
    autocomplete_fields = ["cliente"]
    inlines = [ItemProdutoInline]


@admin.register(ItemProduto)
class ItemProdutoAdmin(admin.ModelAdmin):
    list_display = ("id", "pedido", "produto", "quantidade", "preco", "criado_em")
    list_filter = ("criado_em",)
    fields = ("pedido", "produto", "quantidade", "preco")
    search_fields = ("id", "pedido__id")
    autocomplete_fields = ["produto", "pedido"]
