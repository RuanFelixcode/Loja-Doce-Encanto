from django.db import models


class Cliente(models.Model):
    nome_cliente = models.CharField(max_length=50)
    telefone = models.CharField()
    email = models.EmailField(blank=True, null=True)

    class Meta:
        verbose_name = 'Cliente'
        verbose_name_plural = 'Clientes'

    def __str__(self):
        return self.nome_cliente