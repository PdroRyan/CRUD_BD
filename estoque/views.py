from django.shortcuts import render, get_object_or_404, redirect
from django.db import models
from django.contrib import messages
from django.db.models import Q
from produtos.models import Picole
from ingredientes.models import Ingrediente
from .models import EstoqueIngrediente, EstoquePicole
from .forms import EstoqueIngredienteForm, EstoquePicoleForm

def lista_estoque_picole(request):
    try:
        # Filtros
        search = request.GET.get('search', '')
        estoque_filter = request.GET.get('estoque', '')
        ativo_filter = request.GET.get('ativo', '')
        
        # Buscar estoques de picolé com informações do picolé
        estoques_picole = EstoquePicole.objects.select_related('picole').all()
        
        # Aplicar filtros
        if search:
            estoques_picole = estoques_picole.filter(
                Q(picole__nome__icontains=search) |
                Q(picole__sabor__icontains=search)
            )
        
        if estoque_filter == 'baixo':
            estoques_picole = estoques_picole.filter(quantidade__lte=models.F('minimo'), quantidade__gt=0)
        elif estoque_filter == 'alto':
            estoques_picole = estoques_picole.filter(quantidade__gt=models.F('minimo'))
        elif estoque_filter == 'zero':
            estoques_picole = estoques_picole.filter(quantidade=0)
        
        if ativo_filter == 'true':
            estoques_picole = estoques_picole.filter(picole__ativo=True)
        elif ativo_filter == 'false':
            estoques_picole = estoques_picole.filter(picole__ativo=False)
        
        # Estatísticas para os cards
        total_picoles = EstoquePicole.objects.count()
        picoles_ativos = EstoquePicole.objects.filter(picole__ativo=True).count()
        estoque_baixo = EstoquePicole.objects.filter(quantidade__lte=models.F('minimo'), quantidade__gt=0).count()
        sem_estoque = EstoquePicole.objects.filter(quantidade=0).count()
        
        context = {
            'estoques_picole': estoques_picole,
            'total_picoles': total_picoles,
            'picoles_ativos': picoles_ativos,
            'estoque_baixo': estoque_baixo,
            'sem_estoque': sem_estoque,
            'search': search,
            'estoque_filter': estoque_filter,
            'ativo_filter': ativo_filter,
        }
        
        return render(request, 'estoque/estoque_picole_list.html', context)
    
    except Exception as e:
        messages.error(request, f"Erro ao carregar estoque de picolés: {str(e)}")
        return render(request, 'estoque/estoque_picole_list.html', {'estoques_picole': []})

def editar_estoque_picole(request, pk):
    try:
        estoque_picole = get_object_or_404(EstoquePicole, pk=pk)
        
        if request.method == 'POST':
            form = EstoquePicoleForm(request.POST, instance=estoque_picole)
            if form.is_valid():
                form.save()
                messages.success(request, f'Estoque de {estoque_picole.picole.nome} atualizado com sucesso!')
                return redirect('estoque:lista_estoque_picole')
            else:
                messages.error(request, 'Por favor, corrija os erros abaixo.')
        else:
            form = EstoquePicoleForm(instance=estoque_picole)
        
        return render(request, 'estoque/estoque_picole_edit.html', {
            'form': form,
            'estoque_picole': estoque_picole,
            'picole': estoque_picole.picole
        })
    
    except Exception as e:
        messages.error(request, f"Erro ao editar estoque: {str(e)}")
        return redirect('estoque:lista_estoque_picole')

def lista_estoque_ingrediente(request):
    try:
        # Filtros
        search = request.GET.get('search', '')
        estoque_filter = request.GET.get('estoque', '')
        
        # Buscar estoques de ingredientes com informações do ingrediente
        estoques_ingrediente = EstoqueIngrediente.objects.select_related('ingrediente').all()
        
        # Aplicar filtros
        if search:
            estoques_ingrediente = estoques_ingrediente.filter(
                Q(ingrediente__nome__icontains=search) |
                Q(ingrediente__categoria__icontains=search)
            )
        
        if estoque_filter == 'critico':
            estoques_ingrediente = estoques_ingrediente.filter(quantidade__lte=0)
        elif estoque_filter == 'baixo':
            estoques_ingrediente = estoques_ingrediente.filter(
                quantidade__gt=0, 
                quantidade__lte=models.F('minimo')
            )
        elif estoque_filter == 'normal':
            estoques_ingrediente = estoques_ingrediente.filter(quantidade__gt=models.F('minimo'))
        
        # Estatísticas para os cards
        total_ingredientes = EstoqueIngrediente.objects.count()
        estoque_normal = EstoqueIngrediente.objects.filter(quantidade__gt=models.F('minimo')).count()
        abaixo_minimo = EstoqueIngrediente.objects.filter(quantidade__gt=0, quantidade__lte=models.F('minimo')).count()
        estoque_critico = EstoqueIngrediente.objects.filter(quantidade__lte=0).count()
        
        context = {
            'estoques_ingrediente': estoques_ingrediente,
            'total_ingredientes': total_ingredientes,
            'estoque_normal': estoque_normal,
            'abaixo_minimo': abaixo_minimo,
            'estoque_critico': estoque_critico,
            'search': search,
            'estoque_filter': estoque_filter,
        }
        
        return render(request, 'estoque/estoque_ingrediente_list.html', context)
    
    except Exception as e:
        messages.error(request, f"Erro ao carregar estoque de ingredientes: {str(e)}")
        return render(request, 'estoque/estoque_ingrediente_list.html', {'estoques_ingrediente': []})

def editar_estoque_ingrediente(request, pk):
    try:
        estoque_ingrediente = get_object_or_404(EstoqueIngrediente, pk=pk)
        
        if request.method == 'POST':
            form = EstoqueIngredienteForm(request.POST, instance=estoque_ingrediente)
            if form.is_valid():
                form.save()
                messages.success(request, f'Estoque de {estoque_ingrediente.ingrediente.nome} atualizado com sucesso!')
                return redirect('estoque:lista_estoque_ingrediente')
            else:
                messages.error(request, 'Por favor, corrija os erros abaixo.')
        else:
            form = EstoqueIngredienteForm(instance=estoque_ingrediente)
        
        return render(request, 'estoque/estoque_ingrediente_edit.html', {
            'form': form,
            'estoque_ingrediente': estoque_ingrediente,
            'ingrediente': estoque_ingrediente.ingrediente
        })
    
    except Exception as e:
        messages.error(request, f"Erro ao editar estoque: {str(e)}")
        return redirect('estoque:lista_estoque_ingrediente')