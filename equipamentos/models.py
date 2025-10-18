from django.db import models

class Equipamento(models.Model):
    nome = models.CharField(max_length=100)
    codigo = models.CharField(max_length=50, unique=True)
    descricao = models.TextField(blank=True, null=True)
    quantidade_total = models.PositiveIntegerField(default=0)
    disponiveis = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.nome
