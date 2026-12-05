from django.db import models

# Create your models here.


class Categoria(models.Model):
    nome = models.CharField(max_length=50)
    
    class Meta:
        verbose_name = 'Categoria'
        verbose_name_plural = 'Categorias'
    
    def __str__(self):
        return self.nome


class Produto(models.Model):
    class StatusChoices(models.TextChoices):
        PRONTO = 'PR', 'Pronto'
        ENTREGA = 'EN', 'Entrega'
        ENCOMENDA = 'ENC', 'Encomenda'



    nome_produto = models.CharField(max_length=50)
    descricao = models.TextField()
    imagem = models.ImageField(upload_to='imagem_produto',null = True,blank = True,
    max_length=255)
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    disponivel = models.BooleanField(default=True)
    publicado = models.DateTimeField(auto_now_add=True)
    atualizado = models.DateTimeField(auto_now=True)
    tipo_de_produto = models.CharField(
        max_length=3,
        choices=StatusChoices.choices,
        default=StatusChoices.PRONTO
    )




    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.PROTECT
        )

    class Meta:
        verbose_name = 'Produto'
        verbose_name_plural = 'Produtos'
        
    def __str__(self):
        return self.nome_produto
    
