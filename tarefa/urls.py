from django.urls import path
from .views import lista_tarefas, detalhe_tarefa, editar_tarefa, nova_tarefa, deletar_tarefa, concluir_tarefa, desfazer_tarefa

urlpatterns = [
    path('', lista_tarefas, name='lista_tarefas'),
    path('<int:tarefa_id>/', detalhe_tarefa, name='detalhe_tarefa'),
    path('nova/', nova_tarefa, name='nova_tarefa'),
    path('editar/<int:tarefa_id>/', editar_tarefa, name='editar_tarefa'),
    path('deletar/<int:tarefa_id>/', deletar_tarefa, name='deletar_tarefa'),
    path('concluir/<int:tarefa_id>/', concluir_tarefa, name='concluir_tarefa'),
    path('desfazer/<int:tarefa_id>/', desfazer_tarefa, name='desfazer_tarefa'),
]