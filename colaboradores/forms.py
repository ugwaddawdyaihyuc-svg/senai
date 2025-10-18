from django import forms
from .models import Colaborador

class ColaboradorForm(forms.ModelForm):
    def clean_cpf(self):
        cpf = self.cleaned_data['cpf']
        # Remove pontos e traço
        return cpf.replace('.', '').replace('-', '')

    def clean_telefone(self):
        telefone = self.cleaned_data['telefone']
        if telefone:
            # Remove parênteses, espaço e traço
            return telefone.replace('(', '').replace(')', '').replace(' ', '').replace('-', '')
        return telefone
    class Meta:
        model = Colaborador
        fields = '__all__'
