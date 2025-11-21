from django.db.models import F
from django.core.exceptions import ObjectDoesNotExist
from .models import EstoqueIngrediente, EstoquePicole

def usar_ingrediente(ingrediente, quantidade_usada):
    try:
        estoque = EstoqueIngrediente.objects.get(ingrediente=ingrediente)
        estoque.quantidade = F('quantidade') - quantidade_usada
        estoque.save()
        return True
    except ObjectDoesNotExist:
        return False
    except Exception:
        return False

def vender_picole(picole, quantidade_vendida):
    try:
        estoque = EstoquePicole.objects.get(picole=picole)
        if estoque.quantidade >= quantidade_vendida:
            estoque.quantidade = F('quantidade') - quantidade_vendida
            estoque.save()
            return True
        return False
    except ObjectDoesNotExist:
        return False
    except Exception:
        return False

def verificar_estoque_picole(picole, quantidade=1):
    try:
        estoque = EstoquePicole.objects.get(picole=picole)
        return estoque.quantidade >= quantidade
    except ObjectDoesNotExist:
        return False

def verificar_estoque_ingrediente(ingrediente, quantidade=1):
    try:
        estoque = EstoqueIngrediente.objects.get(ingrediente=ingrediente)
        return estoque.quantidade >= quantidade
    except ObjectDoesNotExist:
        return False