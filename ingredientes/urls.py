from django.urls import path
from . import views

app_name = 'ingredientes'

urlpatterns = [
    path('', views.lista_ingrediente, name='lista_ingrediente'),
    path('criar/', views.criar_ingrediente, name='criar_ingrediente'),
    path('editar/<int:pk>/', views.editar_ingrediente, name='editar_ingrediente'),
    path('deletar/<int:pk>/', views.deletar_ingrediente, name='deletar_ingrediente'),
    path('picole-ingrediente/<int:pk>/remover/', views.remover_ingrediente_picole, name='remover_ingrediente_picole'),
]