from django.db.models.signals import post_save
from django.dispatch import receiver
from ingredientes.models import Ingrediente
from produtos.models import Picole
from .models import EstoqueIngrediente, EstoquePicole

@receiver(post_save, sender=Ingrediente)
def criar_estoque_ingrediente(sender, instance, created, **kwargs):
    if created:
        EstoqueIngrediente.objects.create(ingrediente=instance)

@receiver(post_save, sender=Picole)
def criar_estoque_picole(sender, instance, created, **kwargs):
    if created:
        EstoquePicole.objects.create(picole=instance)