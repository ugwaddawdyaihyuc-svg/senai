from django.urls import path
from . import views
from .devolucao import devolver_equipamento

app_name = 'equipamentos'

urlpatterns = [
    path('', views.listar_equipamentos, name='index'),
    path('cadastrar/', views.cadastrar_equipamento, name='cadastrar'),
    path('editar/<int:id>/', views.editar_equipamento, name='editar'),
    path('excluir/<int:id>/', views.excluir_equipamento, name='excluir'),
    path('devolver/<int:id>/', devolver_equipamento, name='devolver'),
]
