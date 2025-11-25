from .models import Tarefa
from django import forms
from django.forms import ModelForm

class TarefaForm(ModelForm):
    class Meta:
        model = Tarefa
        fields = ['nome', 'descricao']
        widgets = {
            'descricao': forms.Textarea(attrs={'rows': 4, 'cols': 40}),
        }

        labels = {
            'nome': 'Nome da Tarefa',
            'descricao': 'Descrição da Tarefa',
        }

        help_texts = {
            'nome': 'Digite o nome da tarefa.',
            'descricao': 'Descreva a tarefa em detalhes.',
        }