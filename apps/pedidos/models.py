from django.db import models
from clientes.models import Cliente
from produtos.models import Produto
from django.db.models import Sum, F, DecimalField
from decimal import Decimal
# Create your models here.


class Pedido(models.Model):
    class StatusChoices(models.TextChoices):
        PREPARACAO = 'PR', 'Em Preparação'
        ENTREGE = 'EN', 'Entregue'
        CANCELADO = 'CA', 'Cancelado'


    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.PROTECT
    )


    pedido_criado_em = models.DateTimeField(
        auto_now_add=True
    )

    status =  models.CharField(
        max_length=2,
        choices=StatusChoices.choices,
        default=StatusChoices.PREPARACAO
    )


    def __str__(self):
        return str(self.id)

    @property
    def total(self):
        resultado = self.itemproduto_set.aggregate(
            total=Sum(
                F("preco") * F("quantidade"),
                output_field=DecimalField(
                    max_digits=12,
                    decimal_places=2
                )
            )
        )["total"]

        return resultado or Decimal("0.00")

class ItemProduto(models.Model):



    produto = models.ForeignKey(
        Produto,on_delete=models.PROTECT
    )

    pedido = models.ForeignKey(
        Pedido,
    on_delete=models.CASCADE
    )

    quantidade = models.PositiveIntegerField(
        default=1
    )

    preco = models.DecimalField(default=0,max_digits=10, decimal_places=2)

    criado_em = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.quantidade} unidades de {self.produto.nome_produto}"

    class Meta:
        db_table = "item_produto"
        verbose_name = "Item Produto"
        verbose_name_plural = "Item Produtos"
        ordering = ["id"]
