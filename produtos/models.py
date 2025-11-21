from django.db import models

class Tipo(models.Model):
    nome = models.CharField(max_length=50)
    descricao = models.TextField(blank=True)
    ativo = models.BooleanField(default=True)
    adicionado = models.DateTimeField(auto_now_add=True)
    atualizado = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.nome


class Sabor(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True)
    ativo = models.BooleanField(default=True)
    adicionado = models.DateTimeField(auto_now_add=True)
    atualizado = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.nome

class Picole(models.Model):
    nome = models.CharField(max_length=100)
    preco = models.DecimalField(max_digits=8, decimal_places=2)
    tipo = models.ForeignKey(Tipo, on_delete=models.CASCADE, related_name='picoles')
    sabor = models.ForeignKey(Sabor, on_delete=models.CASCADE, related_name='picoles')
    ativo = models.BooleanField(default=True)
    adicionado = models.DateTimeField(auto_now_add=True)
    atualizado = models.DateTimeField(auto_now=True)
