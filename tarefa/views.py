
from django.shortcuts import render,  get_object_or_404,  redirect
from django.contrib import messages
from django.core.paginator import Paginator
from .models import Tarefa
from .forms import TarefaForm

# Create your views here.
def lista_tarefas(request):
    nome = request.GET.get('nome', '')
    data_criacao = request.GET.get('data_criacao', '')
    concluida = request.GET.get('concluida', '')
    tarefas = Tarefa.objects.all()
    if nome:
        tarefas = tarefas.filter(nome__icontains=nome)
    if data_criacao:
        tarefas = tarefas.filter(data_criacao=data_criacao)
    if concluida:
        tarefas = tarefas.filter(concluida=concluida)
    paginator = Paginator(tarefas, 10)  
    page_number = request.GET.get('page')
    tarefas = paginator.get_page(page_number)
    return render(request, 'lista_tarefas.html', {'tarefas': tarefas})

def detalhe_tarefa(request, tarefa_id):
    tarefa = get_object_or_404(Tarefa, id=tarefa_id)
    return render(request, 'detalhe_tarefa.html', {'tarefa': tarefa})

def nova_tarefa(request):
    if request.method == 'POST':
        form = TarefaForm(request.POST)
        if form.is_valid():
            tarefa = form.save()
            messages.success(request, 'Tarefa criada com sucesso!')
            return redirect('lista_tarefas')
    else:
        form = TarefaForm()
    return render(request, 'nova_tarefa.html', {'form': form})

def editar_tarefa(request, tarefa_id):
    tarefa = get_object_or_404(Tarefa, id=tarefa_id)
    if request.method == 'POST':
        form = TarefaForm(request.POST, instance=tarefa)
        if form.is_valid():
            tarefa = form.save()
            messages.success(request, 'Tarefa editada com sucesso!')
            return redirect('lista_tarefas')   
    else:
        form = TarefaForm(instance=tarefa)
    return render(request, 'editar_tarefa.html', {'form': form})

def deletar_tarefa(request, tarefa_id):
    tarefa = get_object_or_404(Tarefa, id=tarefa_id)
    if request.method == 'POST':
        tarefa.delete()
        messages.success(request, 'Tarefa deletada com sucesso!')
        return redirect('lista_tarefas')
    return render(request, 'deletar_tarefa.html', {'tarefa': tarefa})

def concluir_tarefa(request, tarefa_id):
    tarefa = get_object_or_404(Tarefa, id=tarefa_id)
    if request.method == 'POST':
        tarefa.concluida = True
        tarefa.save()
        messages.success(request, 'Tarefa concluída com sucesso!')
        return redirect('lista_tarefas')
    return render(request, 'concluir_tarefa.html', {'tarefa': tarefa})

def desfazer_tarefa(request, tarefa_id):
    tarefa = get_object_or_404(Tarefa, id=tarefa_id)
    if request.method == 'POST':
        tarefa.concluida = False
        tarefa.save()
        messages.success(request, 'Tarefa desfeita com sucesso!')
        return redirect('lista_tarefas')
    return render(request, 'desfazer_tarefa.html', {'tarefa': tarefa})
