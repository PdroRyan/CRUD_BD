from django import forms
from .models import TipoIngrediente, Ingrediente

from ingredientes.models import PicoleIngrediente

class TipoIngredienteForm(forms.ModelForm):
    class Meta:
        model = TipoIngrediente
        fields = ['codigo', 'nome']
        widgets = {
            'codigo': forms.TextInput(attrs={'class':'form-control'}),
            'nome': forms.TextInput(attrs={'class':'form-control'}),
        }

class IngredienteForm(forms.ModelForm):
    class Meta:
        model = Ingrediente
        fields = ['nome', 'descricao', 'tipo', 'ativo']
        widgets = {
            'nome': forms.TextInput(attrs={'class':'form-control'}),
            'descricao': forms.Textarea(attrs={'class':'form-control', 'rows':4}),
            'ativo': forms.CheckboxInput(attrs={'class':'form-check-input'}),
        }

class PicoleIngredienteForm(forms.ModelForm):
    class Meta:
        model = PicoleIngrediente
        fields = ['ingrediente', 'quantidade']
        widgets = {
            'ingrediente': forms.Select(attrs={'class':'form-select'}),
            'quantidade': forms.NumberInput(attrs={'class':'form-control', 'step':'0.01'}),
        }
