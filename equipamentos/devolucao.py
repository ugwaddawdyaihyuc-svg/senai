from django.shortcuts import redirect, get_object_or_404
from emprestimos.models import Emprestimo
from django.utils import timezone
from django.contrib import messages

def devolver_equipamento(request, id):
    if request.method == 'POST':
        # Busca o último empréstimo não devolvido desse equipamento
        emprestimo = Emprestimo.objects.filter(equipamento_id=id).exclude(status='devolvido').order_by('-data_emprestimo').first()
        if emprestimo:
            emprestimo.status = 'devolvido'
            emprestimo.data_devolucao = timezone.now().date()
            emprestimo.save()
            messages.success(request, 'Equipamento devolvido com sucesso!')
        else:
            messages.error(request, 'Nenhum empréstimo ativo encontrado para este equipamento.')
        return redirect('equipamentos:index')
    return redirect('equipamentos:index')
