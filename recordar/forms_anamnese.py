from django import forms
from .models import Anamnese

class AnamneseForm(forms.ModelForm):
    class Meta:
        model = Anamnese
        fields = ['queixa_principal', 'sintomas', 'alergias', 'condicoes_saude', 'medicamentos_em_uso']
        labels = {'queixa_principal': 'Queixa principal', 'sintomas': 'Sintomas', 'alergias': 'Alergias', 'condicoes_saude': 'Condições de saúde', 'medicamentos_em_uso': 'Medicamentos em uso'}
        widgets = {campo: forms.Textarea(attrs={'rows': 2}) for campo in ['queixa_principal', 'sintomas', 'alergias', 'condicoes_saude', 'medicamentos_em_uso']}
