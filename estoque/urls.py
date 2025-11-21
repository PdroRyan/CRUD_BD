from django.urls import path
from . import views

app_name = 'estoque'

urlpatterns = [
    path('picoles/', views.lista_estoque_picole, name='lista_estoque_picole'),
    path('ingredientes/', views.lista_estoque_ingrediente, name='lista_estoque_ingrediente'),
    path('editar/picole/<int:pk>/', views.editar_estoque_picole, name='editar_estoque_picole'),
    path('editar/ingrediente/<int:pk>/', views.editar_estoque_ingrediente, name='editar_estoque_ingrediente'),
]