from django.db import models
from produtos.models import Picole
from ingredientes.models import Ingrediente

class EstoqueIngrediente(models.Model):
    ingrediente = models.OneToOneField(
        Ingrediente, 
        on_delete=models.CASCADE, 
        related_name='estoque'
    )
    quantidade = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    minimo = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    atualizado = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.ingrediente.nome} - {self.quantidade}"

    class Meta:
        verbose_name = "Estoque de Ingrediente"
        verbose_name_plural = "Estoques de Ingredientes"

class EstoquePicole(models.Model):
    picole = models.OneToOneField(
        Picole, 
        on_delete=models.CASCADE, 
        related_name='estoque'
    )
    quantidade = models.IntegerField(default=0)
    minimo = models.IntegerField(default=0)
    atualizado = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.picole.nome} - {self.quantidade}"

    class Meta:
        verbose_name = "Estoque de Picolé"
        verbose_name_plural = "Estoques de Picolés"