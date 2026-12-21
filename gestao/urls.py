from django.urls import include, path
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework.routers import DefaultRouter

from gestao.views import (
    ProjetosPorLinguagemView,
    ProjetoViewSet,
    TarefasPorColaboradorView,
    TarefasPorProjetoView,
    TarefaViewSet,
)
from gestao.views_relatorio import RelatorioAnualView

router = DefaultRouter()
router.register("projetos", ProjetoViewSet, basename="projeto")
router.register("tarefas", TarefaViewSet, basename="tarefa")

urlpatterns = [
    # autenticacao: POST com username e password devolve o token
    path("token/", obtain_auth_token, name="token"),
    # consultas (item g): somente GET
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
    # relatorio anual (item i): somente GET
    path(
        "relatorios/tarefas/<int:ano>/",
        RelatorioAnualView.as_view(),
        name="relatorio-anual",
    ),
    # CRUD (item h): /projetos/ e /tarefas/
    path("", include(router.urls)),
]