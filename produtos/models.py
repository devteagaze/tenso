from django.db import models

# Create your models here.
from django.db import models

class Categoria(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome

class Produto(models.Model):
    nome = models.CharField(max_length=100)
    preco = models.DecimalField(max_digits=8, decimal_places=2)
    descricao = models.TextField(blank=True, null=True)
    estoque = models.IntegerField(default=0)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, related_name='produtos')
    imagem = models.ImageField(upload_to='produtos/', blank=True, null=True)
    promocao = models.BooleanField(default=False)
    data_criacao = models.DateTimeField(auto_now_add=True)
    produtos = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.nome





