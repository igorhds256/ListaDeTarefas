from django.db import models

# Create your models here.
class Tarefa(models.Model):
    
    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    data_criacao = models.DateField(auto_now_add=True)
    data_conclusao = models.DateField(null=True, blank=True)
    concluida = models.BooleanField(default=False)

    def __str__(self):
        return self.nome
    
    class Meta:
        verbose_name = 'Tarefa'
        verbose_name_plural = 'Tarefas'
        ordering = ['-data_criacao']


    
