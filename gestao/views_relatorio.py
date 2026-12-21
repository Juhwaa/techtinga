from django.db.models import Sum
from rest_framework.response import Response
from rest_framework.views import APIView

from gestao.enumerations import Status
from gestao.models import Projeto
from gestao.serializers import TarefaRelatorioSerializer


class RelatorioAnualView(APIView):
    """
    GET /api/relatorios/tarefas/<ano>/
    Projetos com tarefas criadas no ano informado, com o totalizador
    de tarefas concluidas (DONE) e atrasadas (DELAYED) de cada projeto.
    """

    def get(self, request, ano):
        projetos = (
            Projeto.objects.filter(tarefas__criacao__year=ano)
            .distinct()
            .order_by("inicio", "codigo")
        )

        lista_projetos = []

        for projeto in projetos:
            tarefas_ano = projeto.tarefas.filter(criacao__year=ano).order_by("criacao")

            resumo = {}

            for chave, situacao in [
                ("tarefas_concluidas", Status.DONE),
                ("tarefas_atrasadas", Status.DELAYED),
            ]:
                selecionadas = tarefas_ano.filter(status=situacao)
                totais = selecionadas.aggregate(
                    estimadas=Sum("estimativa_horas"),
                    registradas=Sum("horas_registradas"),
                )

                resumo[chave] = {
                    "quantidade": selecionadas.count(),
                    "horas_estimadas": totais["estimadas"] or 0,
                    "horas_registradas": totais["registradas"] or 0,
                    "tarefas": TarefaRelatorioSerializer(selecionadas, many=True).data,
                }

            lista_projetos.append(
                {
                    "nome": projeto.nome,
                    "inicio": str(projeto.inicio),
                    "previsao_termino": str(projeto.previsao_termino),
                    "orcamento": str(projeto.orcamento),
                    "resumo": resumo,
                }
            )

        return Response({"ano": ano, "projetos": lista_projetos})