# produtos/forms.py - CORRIGIDO
from django import forms
from .models import Tipo, Sabor, Picole
from ingredientes.models import Ingrediente

class TipoForm(forms.ModelForm):
    class Meta:
        model = Tipo
        fields = ['nome', 'descricao', 'ativo']
        widgets = {
            'nome': forms.TextInput(attrs={'class':'form-control'}),
            'descricao': forms.Textarea(attrs={'class':'form-control', 'rows':4}),
            'ativo': forms.CheckboxInput(attrs={'class':'form-check-input'})
        }

class SaborForm(forms.ModelForm):
    class Meta:
        model = Sabor
        fields = ['nome', 'descricao', 'ativo']
        widgets = {
            'nome': forms.TextInput(attrs={'class':'form-control'}),
            'descricao': forms.Textarea(attrs={'class':'form-control', 'rows':4}),
            'ativo': forms.CheckboxInput(attrs={'class':'form-check-input'})
        }

class PicoleForm(forms.ModelForm):
    class Meta:
        model = Picole
        fields = ['nome', 'preco', 'tipo', 'sabor', 'ativo']
        widgets = {
            'nome': forms.TextInput(attrs={'class':'form-control'}),
            'preco': forms.NumberInput(attrs={'class':'form-control', 'step':'0.01'}),
            'tipo': forms.Select(attrs={'class':'form-select'}),
            'sabor': forms.Select(attrs={'class':'form-select'}),
            'ativo': forms.CheckboxInput(attrs={'class':'form-check-input'})
        }

# Formulário especial para criar picolé com ingredientes
class PicoleCreateForm(forms.Form):
    nome = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={'class':'form-control'}),
        label='Nome do Picolé'
    )
    preco = forms.DecimalField(
        max_digits=8,
        decimal_places=2,
        widget=forms.NumberInput(attrs={'class':'form-control', 'step':'0.01'}),
        label='Preço (R$)'
    )
    tipo = forms.ModelChoiceField(
        queryset=Tipo.objects.all(),
        widget=forms.Select(attrs={'class':'form-select'}),
        label='Tipo'
    )
    sabor = forms.ModelChoiceField(
        queryset=Sabor.objects.all(),
        widget=forms.Select(attrs={'class':'form-select'}),
        label='Sabor'
    )
    ingredientes = forms.ModelMultipleChoiceField(
        queryset=Ingrediente.objects.filter(ativo=True),
        widget=forms.SelectMultiple(attrs={'class': 'form-select', 'size': '6'}),
        required=False,
        label="Ingredientes"
    )
    ativo = forms.BooleanField(
        initial=True,
        required=False,
        widget=forms.CheckboxInput(attrs={'class':'form-check-input'}),
        label='Picolé Ativo'
    )