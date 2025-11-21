from django.contrib import admin
from .models import Tipo, Sabor, Picole

@admin.register(Tipo)
class TipoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'ativo', 'adicionado', 'atualizado')
    search_fields = ('nome',)

@admin.register(Sabor)
class SaborAdmin(admin.ModelAdmin):
    list_display = ('nome', 'ativo', 'adicionado', 'atualizado')
    search_fields = ('nome',)

@admin.register(Picole)
class PicoleAdmin(admin.ModelAdmin):
    list_display = ('nome', 'tipo', 'sabor', 'preco', 'ativo', 'adicionado', 'atualizado')
    list_filter = ('tipo', 'sabor', 'ativo')
    search_fields = ('nome',)
