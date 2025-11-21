from django.shortcuts import render, redirect, get_object_or_404
from .models import Tipo, Sabor, Picole
from .forms import TipoForm, SaborForm, PicoleForm
from ingredientes.models import Ingrediente, PicoleIngrediente  # ADICIONE ESTA LINHA
from ingredientes.forms import PicoleIngredienteForm
from django.contrib import messages

from django.contrib import messages 

# ==============================
#          CRUD - Picolé
# ==============================
# produtos/views.py - ATUALIZAR criar_picole
# produtos/views.py - ATUALIZAR criar_picole
def criar_picole(request):
    if request.method == 'POST':
        # Use o PicoleForm normal primeiro
        form = PicoleForm(request.POST)
        if form.is_valid():
            picole = form.save()
            messages.success(request, f'Picolé {picole.nome} criado com sucesso!')
            # Redireciona para a edição onde pode adicionar ingredientes
            return redirect('produtos:editar_picole', pk=picole.pk)
    else:
        form = PicoleForm()
    
    return render(request, 'produtos/picole_create.html', {'form': form})

# produtos/views.py - ATUALIZAR lista_picole
def lista_picole(request):
    picoles = Picole.objects.prefetch_related('ingredientes_picole__ingrediente').all()
    return render(request, 'produtos/picole_list.html', {'picoles': picoles})

# produtos/views.py - ATUALIZAR editar_picole
def editar_picole(request, pk):
    picole = get_object_or_404(Picole, pk=pk)
    ingredientes_picole = PicoleIngrediente.objects.filter(picole=picole)
    
    # Form para adicionar novo ingrediente
    ingrediente_form = PicoleIngredienteForm()
    
    if request.method == 'POST':
        # Verifica se é para adicionar ingrediente
        if 'adicionar_ingrediente' in request.POST:
            ingrediente_form = PicoleIngredienteForm(request.POST)
            if ingrediente_form.is_valid():
                # Verifica se o ingrediente já existe para este picolé
                ingrediente_existente = PicoleIngrediente.objects.filter(
                    picole=picole,
                    ingrediente=ingrediente_form.cleaned_data['ingrediente']
                ).exists()
                
                if not ingrediente_existente:
                    ingrediente_picole = ingrediente_form.save(commit=False)
                    ingrediente_picole.picole = picole
                    ingrediente_picole.save()
                    messages.success(request, 'Ingrediente adicionado com sucesso!')
                else:
                    messages.error(request, 'Este ingrediente já foi adicionado ao picolé.')
                
                return redirect('produtos:editar_picole', pk=picole.pk)
        
        # Verifica se é para atualizar o picolé
        elif 'atualizar_picole' in request.POST:
            form = PicoleForm(request.POST, instance=picole)
            if form.is_valid():
                form.save()
                messages.success(request, f'Picolé {picole.nome} atualizado com sucesso!')
                return redirect('produtos:lista_picole')
    
    else:
        form = PicoleForm(instance=picole)
    
    context = {
        'form': form,
        'picole': picole,
        'ingredientes_picole': ingredientes_picole,
        'ingrediente_form': ingrediente_form,
    }
    return render(request, 'produtos/picole_update.html', context)


def deletar_picole(request, pk):
    picole = get_object_or_404(Picole, pk=pk)
    if request.method == 'POST':
        picole.delete()
        messages.success(request, f'Picolé {picole.nome} excluído com sucesso!')
        return redirect('produtos:lista_picole')
    return render(request, 'produtos/picole_delete.html', {'picole': picole})

# ==============================
#          CRUD - Sabor
# ==============================

def criar_sabor(request):
    if request.method == 'POST':
        form = SaborForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('produtos:lista_sabores')
    else:
        form = SaborForm()
    return render(request, 'produtos/sabor_create.html', {'form': form})


def lista_sabores(request):
    sabores = Sabor.objects.all()
    return render(request, 'produtos/sabor_list.html', {'sabores': sabores})


def editar_sabor(request, pk):
    sabor = get_object_or_404(Sabor, pk=pk)
    if request.method == 'POST':
        form = SaborForm(request.POST, instance=sabor)
        if form.is_valid():
            form.save()
            return redirect('produtos:lista_sabores')
    else:
        form = SaborForm(instance=sabor)
    return render(request, 'produtos/sabor_update.html', {'form': form, 'sabor': sabor})


def deletar_sabor(request, pk):
    sabor = get_object_or_404(Sabor, pk=pk)
    if request.method == 'POST':
        sabor.delete()
        return redirect('produtos:lista_sabores')
    return render(request, 'produtos/sabor_delete.html', {'sabor': sabor})

# ==============================
#          CRUD - Tipo
# ==============================

def criar_tipo(request):
    if request.method == 'POST':
        form = TipoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('produtos:criar_tipo')
    else:
        form = TipoForm()
    return render(request, 'produtos/tipo_create.html', {'form': form})


def lista_tipos(request):
    tipos = Tipo.objects.all()
    return render(request, 'produtos/tipo_list.html', {'tipos': tipos})


def editar_tipo(request, pk):
    tipo = get_object_or_404(Tipo, pk=pk)
    if request.method == 'POST':
        form = TipoForm(request.POST, instance=tipo)
        if form.is_valid():
            form.save()
            return redirect('produtos:lista_tipos')
    else:
        form = TipoForm(instance=tipo)
    return render(request, 'produtos/tipo_update.html', {'form': form, 'tipo': tipo})


def deletar_tipo(request, pk):
    tipo = get_object_or_404(Tipo, pk=pk)
    if request.method == 'POST':
        tipo.delete()
        return redirect('produtos:lista_tipos')
    return render(request, 'produtos/tipo_delete.html', {'tipo': tipo})
