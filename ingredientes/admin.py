from django.contrib import admin
from .models import TipoIngrediente, Ingrediente, PicoleIngrediente

@admin.register(TipoIngrediente)
class TipoIngredienteAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'nome')
    search_fields = ('nome',)

@admin.register(Ingrediente)
class IngredienteAdmin(admin.ModelAdmin):
    list_display = ('nome', 'tipo', 'ativo', 'adicionado', 'atualizado')
    list_filter = ('tipo', 'ativo')
    search_fields = ('nome',)

@admin.register(PicoleIngrediente)
class PicoleIngredienteAdmin(admin.ModelAdmin):
    list_display = ('picole', 'ingrediente')
    search_fields = ('picole__nome', 'ingrediente__nome')
