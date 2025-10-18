
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Emprestimo
from .forms import EmprestimoForm
from django.utils import timezone

def listar_emprestimos(request):
    if request.method == 'POST':
        # Renovação de prazo
        emprestimo_id = request.POST.get('emprestimo_id')
        novo_prazo = request.POST.get('novo_prazo')
        if emprestimo_id and novo_prazo:
            emprestimo = Emprestimo.objects.filter(id=emprestimo_id).first()
            if emprestimo:
                from datetime import datetime
                try:
                    nova_data = datetime.strptime(novo_prazo, '%Y-%m-%d').date()
                    if nova_data <= timezone.now().date():
                        messages.error(request, 'A nova data deve ser posterior à data atual.')
                    else:
                        emprestimo.data_prevista_devolucao = nova_data
                        emprestimo.save()
                        messages.success(request, 'Prazo renovado com sucesso!')
                except Exception:
                    messages.error(request, 'Data inválida.')
            else:
                messages.error(request, 'Empréstimo não encontrado.')
        # Alteração de status
        elif 'alterar_status' in request.POST:
            emprestimo_id = request.POST.get('alterar_status')
            novo_status = request.POST.get(f'novo_status_{emprestimo_id}')
            if emprestimo_id and novo_status:
                emprestimo = Emprestimo.objects.filter(id=emprestimo_id).first()
                if emprestimo and novo_status in ['emprestado', 'em_uso', 'fornecido', 'devolvido']:
                    emprestimo.status = novo_status
                    if novo_status == 'devolvido':
                        from django.utils import timezone
                        emprestimo.data_devolucao = timezone.now().date()
                        # Aumenta a quantidade disponível do equipamento
                        equipamento = emprestimo.equipamento
                        equipamento.quantidade_total += 1
                        equipamento.save()
                    emprestimo.save()
                    messages.success(request, 'Status alterado com sucesso!')
                else:
                    messages.error(request, 'Status inválido ou empréstimo não encontrado.')
            else:
                messages.error(request, 'Selecione um status válido.')
        # Devolução direta
        elif 'devolver' in request.POST:
            emprestimo_id = request.POST.get('devolver')
            emprestimo = Emprestimo.objects.filter(id=emprestimo_id).first()
            if emprestimo:
                emprestimo.status = 'devolvido'
                from django.utils import timezone
                emprestimo.data_devolucao = timezone.now().date()
                equipamento = emprestimo.equipamento
                equipamento.quantidade_total += 1
                equipamento.save()
                emprestimo.save()
                messages.success(request, 'Equipamento devolvido com sucesso!')
            else:
                messages.error(request, 'Empréstimo não encontrado para devolução.')
    emprestimos = Emprestimo.objects.select_related('colaborador', 'equipamento').filter(status__in=['emprestado', 'em_uso', 'fornecido']).order_by('-data_emprestimo')
    return render(request, 'emprestimos/listar.html', {'emprestimos': emprestimos})

def cadastrar_emprestimo(request):
    if request.method == 'POST':
        form = EmprestimoForm(request.POST)
        if form.is_valid():
            # Validação: data prevista > hoje
            data_prevista = form.cleaned_data['data_prevista_devolucao']
            if data_prevista <= timezone.now().date():
                messages.error(request, 'A data prevista de devolução deve ser posterior à data atual.')
            else:
                emprestimo = form.save(commit=False)
                equipamento = emprestimo.equipamento
                if equipamento.quantidade_total > 0:
                    equipamento.quantidade_total -= 1
                    equipamento.save()
                    emprestimo.status = 'emprestado'
                    emprestimo.save()
                    messages.success(request, 'Empréstimo cadastrado com sucesso!')
                else:
                    messages.error(request, 'Não há unidades disponíveis para empréstimo.')
                return redirect('emprestimos:cadastrar')
        # Não adiciona mensagem de erro global, apenas erros de formulário serão exibidos
    else:
        form = EmprestimoForm()
    return render(request, 'emprestimos/cadastrar.html', {'form': form})

def editar_emprestimo(request, pk):
    emprestimo = get_object_or_404(Emprestimo, pk=pk)
    if request.method == 'POST':
        form = EmprestimoForm(request.POST, instance=emprestimo)
        if form.is_valid():
            data_prevista = form.cleaned_data['data_prevista_devolucao']
            if data_prevista <= timezone.now().date():
                messages.error(request, 'A data prevista de devolução deve ser posterior à data atual.')
            else:
                form.save()
                messages.success(request, 'Empréstimo atualizado com sucesso!')
                return redirect('listar_emprestimos')
        # Não adiciona mensagem de erro global, apenas erros de formulário serão exibidos
    else:
        form = EmprestimoForm(instance=emprestimo)
    return render(request, 'emprestimos/cadastrar.html', {'form': form, 'edicao': True, 'emprestimo': emprestimo})

def excluir_emprestimo(request, pk):
    emprestimo = get_object_or_404(Emprestimo, pk=pk)
    if request.method == 'POST':
        emprestimo.delete()
        messages.success(request, 'Empréstimo excluído com sucesso!')
        return redirect('listar_emprestimos')
    return render(request, 'emprestimos/confirmar_exclusao.html', {'emprestimo': emprestimo})
