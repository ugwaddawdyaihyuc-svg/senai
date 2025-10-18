from django.urls import path
from . import views
from .renovacao import renovar_prazo

app_name = 'emprestimos'

urlpatterns = [
    path('', views.listar_emprestimos, name='listar_emprestimos'),
    path('cadastrar/', views.cadastrar_emprestimo, name='cadastrar'),
    path('editar/<int:pk>/', views.editar_emprestimo, name='editar'),
    path('excluir/<int:pk>/', views.excluir_emprestimo, name='excluir'),
    path('renovar/<int:pk>/', renovar_prazo, name='renovar_prazo'),
]
