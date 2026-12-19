from django.urls import path

from gestao.views import (
    ProjetosPorLinguagemView,
    TarefasPorColaboradorView,
    TarefasPorProjetoView,
)

urlpatterns = [
    path(
        "consultas/projetos/",
        ProjetosPorLinguagemView.as_view(),
        name="consulta-projetos-linguagem",
    ),
    path(
        "consultas/projetos/<uuid:projeto_id>/tarefas/",
        TarefasPorProjetoView.as_view(),
        name="consulta-tarefas-projeto",
    ),
    path(
        "consultas/tarefas/",
        TarefasPorColaboradorView.as_view(),
        name="consulta-tarefas-colaborador",
    ),
]