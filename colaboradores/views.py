from django.shortcuts import render, redirect, get_object_or_404
from .models import Colaborador
from .forms import ColaboradorForm
from django.contrib import messages

def listar_colaboradores(request):
    colaboradores = Colaborador.objects.all()
    return render(request, 'colaboradores/listar.html', {'colaboradores': colaboradores})

def cadastrar_colaborador(request):
    if request.method == 'POST':
        form = ColaboradorForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Colaborador cadastrado com sucesso!')
            return redirect('colaboradores:listar')
        else:
            messages.error(request, 'Erro ao cadastrar colaborador.')
        return render(request, 'colaboradores/cadastrar.html', {'form': form})
    else:
        form = ColaboradorForm()
        return render(request, 'colaboradores/cadastrar.html', {'form': form})

def editar_colaborador(request, id):
    colaborador = get_object_or_404(Colaborador, id=id)
    form = ColaboradorForm(request.POST or None, instance=colaborador)
    if form.is_valid():
        form.save()
        messages.success(request, 'Colaborador atualizado com sucesso!')
        return redirect('colaboradores:listar')
    return render(request, 'colaboradores/cadastrar.html', {'form': form})

def excluir_colaborador(request, id):
    colaborador = get_object_or_404(Colaborador, id=id)
    if request.method == 'POST':
        colaborador.delete()
        messages.success(request, 'Colaborador excluído!')
        return redirect('colaboradores:listar')
    return render(request, 'colaboradores/confirmar_exclusao.html', {'colaborador': colaborador})

def relatorio_colaboradores(request):
    from emprestimos.models import Emprestimo
    if request.method == 'POST':
        emprestimo_id = request.POST.get('emprestimo_id')
        novo_prazo = request.POST.get('novo_prazo')
        if emprestimo_id and novo_prazo:
            return redirect('emprestimos:renovar_prazo', pk=emprestimo_id)
    q = request.GET.get('q', '').strip()
    produto = request.GET.get('produto', '').strip()
    status = request.GET.get('status', '').strip()
    data_ini = request.GET.get('data_ini', '').strip()
    data_fim = request.GET.get('data_fim', '').strip()
    resultados = None
    emprestimos = Emprestimo.objects.all().order_by('-data_emprestimo')
    # Filtro colaborador + equipamento (AND)
    if q and produto:
        exatos = emprestimos.filter(colaborador__nome__iexact=q, equipamento__nome__iexact=produto)
        if exatos.exists():
            emprestimos = exatos
        else:
            emprestimos = emprestimos.filter(colaborador__nome__icontains=q, equipamento__nome__icontains=produto)
    elif q:
        exatos = emprestimos.filter(colaborador__nome__iexact=q)
        if exatos.exists():
            emprestimos = exatos
        else:
            emprestimos = emprestimos.filter(colaborador__nome__icontains=q)
    elif produto:
        exatos_prod = emprestimos.filter(equipamento__nome__iexact=produto)
        if exatos_prod.exists():
            emprestimos = exatos_prod
        else:
            emprestimos = emprestimos.filter(equipamento__nome__icontains=produto)
    if status:
        emprestimos = emprestimos.filter(status=status)
    from django.utils.dateparse import parse_date
    if data_ini and data_fim and data_ini == data_fim:
        data_especifica = parse_date(data_ini)
        if data_especifica:
            emprestimos = emprestimos.filter(data_emprestimo__date=data_especifica)
    else:
        if data_ini:
            data_ini_parsed = parse_date(data_ini)
            if data_ini_parsed:
                emprestimos = emprestimos.filter(data_emprestimo__date__gte=data_ini_parsed)
        if data_fim and not data_ini:
            data_fim_parsed = parse_date(data_fim)
            if data_fim_parsed:
                emprestimos = emprestimos.filter(data_emprestimo__date=data_fim_parsed)
        elif data_fim:
            data_fim_parsed = parse_date(data_fim)
            if data_fim_parsed:
                emprestimos = emprestimos.filter(data_emprestimo__date__lte=data_fim_parsed)
    resultados = [
        {
            'id': e.id,
            'colaborador': e.colaborador.nome,
            'equipamento': e.equipamento.nome,
            'data_emprestimo': e.data_emprestimo.strftime('%d/%m/%Y %H:%M'),
            'data_prevista_devolucao': e.data_prevista_devolucao.strftime('%d/%m/%Y'),
            'status': e.get_status_display().split()[0],
        }
        for e in emprestimos
    ]
    # Para o select de status e produto
    status_choices = Emprestimo.STATUS_CHOICES
    from equipamentos.models import Equipamento
    produtos = Equipamento.objects.all()
    return render(request, 'colaboradores/relatorio.html', {
        'resultados': resultados,
        'status_choices': status_choices,
        'produtos': produtos,
        'filtros': {
            'q': q,
            'produto': produto,
            'status': status,
            'data_ini': data_ini,
            'data_fim': data_fim,
        }
    })
