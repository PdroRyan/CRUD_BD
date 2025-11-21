from django.contrib import admin
from .models import EstoqueIngrediente, EstoquePicole

@admin.register(EstoqueIngrediente)
class EstoqueIngredienteAdmin(admin.ModelAdmin):
    list_display = ['ingrediente', 'quantidade', 'minimo', 'atualizado']
    list_filter = ['ingrediente']  
    search_fields = ['ingrediente__nome']
    readonly_fields = ['atualizado']