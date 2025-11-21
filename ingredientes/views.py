from django.shortcuts import render, redirect, get_object_or_404
from .models import TipoIngrediente, Ingrediente, PicoleIngrediente
from .forms import IngredienteForm


from django.contrib import messages
from django.shortcuts import redirect, get_object_or_404
from .models import PicoleIngrediente

# ==============================
#          Ingredientes
# ==============================

def criar_ingrediente(request):
    if request.method == 'POST':
        form = IngredienteForm(request.POST)
        if form.is_valid():
            ingrediente = form.save(commit=False)
            # Define um tipo padrão automaticamente
            from .models import TipoIngrediente
            tipo_padrao, created = TipoIngrediente.objects.get_or_create(
                codigo='UN', 
                defaults={'nome': 'Unidade'}
            )
            ingrediente.tipo = tipo_padrao
            ingrediente.save()
            
            messages.success(request, f'Ingrediente {ingrediente.nome} criado com sucesso!')
            return redirect('ingredientes:lista_ingrediente')
        else:
            messages.error(request, 'Erro ao cadastrar ingrediente. Verifique os dados.')
    else:
        form = IngredienteForm()
    
    return render(request, 'ingredientes/ingrediente_create.html', {'form': form})


def lista_ingrediente(request):
    ingredientes = Ingrediente.objects.all()
    return render(request, 'ingredientes/ingrediente_list.html', {'ingredientes': ingredientes})


def editar_ingrediente(request, pk):
    ingrediente = get_object_or_404(Ingrediente, pk=pk)
    if request.method == 'POST':
        form = IngredienteForm(request.POST, instance=ingrediente)
        if form.is_valid():
            form.save()
            return redirect('ingredientes:lista_ingrediente')
    else:
        form = IngredienteForm(instance=ingrediente)
    return render(request, 'ingredientes/ingrediente_update.html', {'form': form, 'ingrediente': ingrediente})


def deletar_ingrediente(request, pk):
    ingrediente = get_object_or_404(Ingrediente, pk=pk)
    if request.method == 'POST':
        ingrediente.delete()
        return redirect('ingredientes:lista_ingrediente')
    return render(request, 'ingredientes/ingrediente_delete.html', {'ingrediente': ingrediente})

def remover_ingrediente_picole(request, pk):
    ingrediente_picole = get_object_or_404(PicoleIngrediente, pk=pk)
    picole_pk = ingrediente_picole.picole.pk
    if request.method == 'POST':
        ingrediente_picole.delete()
        messages.success(request, 'Ingrediente removido do picolé!')
    return redirect('produtos:editar_picole', pk=picole_pk)