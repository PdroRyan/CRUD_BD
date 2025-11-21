from django.urls import path
from . import views

app_name = 'produtos'

urlpatterns = [
    # ==============================
    #          Picolés
    # ==============================
    path('picoles/', views.lista_picole, name='lista_picole'),
    path('picoles/criar/', views.criar_picole, name='criar_picole'),
    path('picoles/editar/<int:pk>/', views.editar_picole, name='editar_picole'),
    path('picoles/deletar/<int:pk>/', views.deletar_picole, name='deletar_picole'),

    # ==============================
    #          Sabores
    # ==============================
    path('sabores/', views.lista_sabores, name='lista_sabores'),
    path('sabores/criar/', views.criar_sabor, name='criar_sabor'),
    path('sabores/editar/<int:pk>/', views.editar_sabor, name='editar_sabor'),
    path('sabores/deletar/<int:pk>/', views.deletar_sabor, name='deletar_sabor'),

    # ==============================
    #          Tipos
    # ==============================
    path('tipos/', views.lista_tipos, name='lista_tipos'),
    path('tipos/criar/', views.criar_tipo, name='criar_tipo'),
    path('tipos/editar/<int:pk>/', views.editar_tipo, name='editar_tipo'),
    path('tipos/deletar/<int:pk>/', views.deletar_tipo, name='deletar_tipo'),
]