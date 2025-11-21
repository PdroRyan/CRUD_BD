from django.db import models
from produtos.models import Picole

class TipoIngrediente(models.Model):
    codigo = models.CharField(max_length=1, unique=True)
    nome = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.nome


class Ingrediente(models.Model):
    nome = models.CharField(max_length=50)
    descricao = models.TextField(blank=True)
    tipo = models.ForeignKey(TipoIngrediente, on_delete=models.PROTECT, related_name='ingredientes', null=True, blank=True)  # ADICIONE null=True, blank=True
    ativo = models.BooleanField(default=True)
    adicionado = models.DateTimeField(auto_now_add=True)
    atualizado = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.nome

class PicoleIngrediente(models.Model):
    picole = models.ForeignKey(Picole, on_delete=models.CASCADE, related_name='ingredientes_picole')
    ingrediente = models.ForeignKey(Ingrediente, on_delete=models.CASCADE, related_name='picoles_ingrediente')
    quantidade = models.DecimalField(max_digits=10, decimal_places=2, default=0)  # NOVO CAMPO

    class Meta:
        unique_together = ('picole', 'ingrediente')
        verbose_name = "Composição do Picolé"
        verbose_name_plural = "Composições dos Picolés"

    def __str__(self):
        return f"{self.picole} - {self.ingrediente} ({self.quantidade})"
