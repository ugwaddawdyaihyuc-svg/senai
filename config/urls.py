from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('', lambda request: redirect('emprestimos:listar_emprestimos')),
    path('admin/', admin.site.urls),
    path('colaboradores/', include(('colaboradores.urls', 'colaboradores'), namespace='colaboradores')),
    path('equipamentos/', include(('equipamentos.urls', 'equipamentos'), namespace='equipamentos')),
    path('emprestimos/', include(('emprestimos.urls', 'emprestimos'), namespace='emprestimos')),
]
