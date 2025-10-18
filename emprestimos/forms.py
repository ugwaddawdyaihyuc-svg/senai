from django import forms
from .models import Emprestimo

class EmprestimoForm(forms.ModelForm):
    def clean(self):
        cleaned_data = super().clean()
        equipamento = cleaned_data.get('equipamento')
        if equipamento:
            from .models import Emprestimo
            emprestados = Emprestimo.objects.filter(equipamento=equipamento, status__in=['emprestado', 'em_uso', 'fornecido']).count()
            if emprestados >= equipamento.quantidade_total:
                raise forms.ValidationError("Não tem mais esse item disponível.")
        return cleaned_data
    class Meta:
        model = Emprestimo
        exclude = ['status']
        widgets = {
            'data_prevista_devolucao': forms.DateInput(attrs={'type': 'date'}),
            'data_devolucao': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Remove o campo status do formulário
        if 'status' in self.fields:
            self.fields.pop('status')

    def clean_data_prevista_devolucao(self):
        from django.utils import timezone
        data_prevista = self.cleaned_data['data_prevista_devolucao']
        if data_prevista <= timezone.now().date():
            raise forms.ValidationError('A data prevista de devolução deve ser posterior à data atual.')
        return data_prevista
