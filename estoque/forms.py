from django import forms
from .models import EstoqueIngrediente, EstoquePicole

class EstoqueIngredienteForm(forms.ModelForm):
    class Meta:
        model = EstoqueIngrediente
        fields = ['ingrediente', 'quantidade', 'minimo']
        widgets = {
            'ingrediente': forms.Select(attrs={'class':'form-select'}),
            'quantidade': forms.NumberInput(attrs={'class':'form-control', 'step':'0.01'}),
            'minimo': forms.NumberInput(attrs={'class':'form-control', 'step':'0.01'}),
        }

class EstoquePicoleForm(forms.ModelForm):
    class Meta:
        model = EstoquePicole
        fields = ['picole', 'quantidade', 'minimo']
        widgets = {
            'picole': forms.Select(attrs={'class':'form-select'}),
            'quantidade': forms.NumberInput(attrs={'class':'form-control'}),
            'minimo': forms.NumberInput(attrs={'class':'form-control'}),
        }