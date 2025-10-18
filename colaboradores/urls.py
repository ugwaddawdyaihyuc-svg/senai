from django.urls import path
from . import views

app_name = 'colaboradores'

urlpatterns = [
    path('', views.listar_colaboradores, name='listar'),
    path('cadastrar/', views.cadastrar_colaborador, name='cadastrar'),
    path('editar/<int:id>/', views.editar_colaborador, name='editar'),
    path('excluir/<int:id>/', views.excluir_colaborador, name='excluir'),
    path('relatorio/', views.relatorio_colaboradores, name='relatorio'),
]
