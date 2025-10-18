
from django.shortcuts import render, redirect, get_object_or_404

from .models import Equipamento
from .forms import EquipamentoForm
from django.contrib import messages

def listar_equipamentos(request):
    from emprestimos.models import Emprestimo
    equipamentos = Equipamento.objects.all()
    equipamentos_status = []
    for eq in equipamentos:
        ultimo_emprestimo = Emprestimo.objects.filter(equipamento=eq).order_by('-data_emprestimo').first()
        status = ultimo_emprestimo.get_status_display() if ultimo_emprestimo else 'Sem registro'
        equipamentos_status.append({
            'equipamento': eq,
            'status': status,
        })
    return render(request, 'equipamentos/listar.html', {'equipamentos_status': equipamentos_status})

def cadastrar_equipamento(request):
    if request.method == 'POST':
        form = EquipamentoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Equipamento cadastrado com sucesso!')
            return redirect('equipamentos:index')
        else:
            messages.error(request, 'Erro ao cadastrar equipamento.')
        return render(request, 'equipamentos/cadastrar.html', {'form': form, 'edicao': False})
    else:
        form = EquipamentoForm()
        return render(request, 'equipamentos/cadastrar.html', {'form': form, 'edicao': False})

def editar_equipamento(request, id):
    equipamento = get_object_or_404(Equipamento, id=id)
    if request.method == 'POST':
        form = EquipamentoForm(request.POST, instance=equipamento)
        if form.is_valid():
            form.save()
            messages.success(request, 'Equipamento atualizado com sucesso!')
            return redirect('equipamentos:index')
        else:
            messages.error(request, 'Erro ao atualizar equipamento.')
        return render(request, 'equipamentos/cadastrar.html', {'form': form, 'edicao': True})
    else:
        form = EquipamentoForm(instance=equipamento)
        return render(request, 'equipamentos/cadastrar.html', {'form': form, 'edicao': True})

def excluir_equipamento(request, id):
    equipamento = get_object_or_404(Equipamento, id=id)
    if request.method == 'POST':
        equipamento.delete()
        return redirect('equipamentos:index')
    return render(request, 'equipamentos/confirmar_exclusao.html', {'equipamento': equipamento})

