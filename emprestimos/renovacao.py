from django.shortcuts import redirect, get_object_or_404
from django.contrib import messages
from django.utils import timezone
from emprestimos.models import Emprestimo

def renovar_prazo(request, pk):
    if request.method == 'POST':
        novo_prazo = request.POST.get('novo_prazo')
        emprestimo = get_object_or_404(Emprestimo, pk=pk)
        if novo_prazo:
            try:
                from datetime import datetime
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
            messages.error(request, 'Informe uma nova data.')
        return redirect(request.META.get('HTTP_REFERER', '/'))
    return redirect('/')
