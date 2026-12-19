from django.shortcuts import get_object_or_404
from django.utils.dateparse import parse_date
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from gestao.models import Projeto, Tarefa
from gestao.serializers import ProjetoSerializer, TarefaSerializer


class ProjetosPorLinguagemView(APIView):
    """
    GET /api/consultas/projetos/?inicio=AAAA-MM-DD&fim=AAAA-MM-DD&linguagem=PYTHON
    """

    def get(self, request):
        texto_inicio = request.query_params.get("inicio")
        texto_fim = request.query_params.get("fim")
        linguagem = request.query_params.get("linguagem")

        if texto_inicio is None or texto_fim is None or linguagem is None:
            return Response(
                {"erro": "Informe os parametros inicio, fim e linguagem."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            inicio = parse_date(texto_inicio)
            fim = parse_date(texto_fim)
        except ValueError:
            inicio = None
            fim = None

        if inicio is None or fim is None:
            return Response(
                {"erro": "Datas invalidas. Use o formato AAAA-MM-DD."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            projetos = Projeto.objects.listar_projetos_linguagem(inicio, fim, linguagem)
        except ValueError as erro:
            return Response({"erro": str(erro)}, status=status.HTTP_400_BAD_REQUEST)

        serializer = ProjetoSerializer(projetos, many=True)
        return Response(serializer.data)


class TarefasPorProjetoView(APIView):
    """
    GET /api/consultas/projetos/<id do projeto>/tarefas/
    """

    def get(self, request, projeto_id):
        projeto = get_object_or_404(Projeto, pk=projeto_id)
        tarefas = Tarefa.objects.listar_tarefas_projeto(projeto)

        serializer = TarefaSerializer(tarefas, many=True)
        return Response(serializer.data)


class TarefasPorColaboradorView(APIView):
    """
    GET /api/consultas/tarefas/?responsavel=Nome do colaborador
    """

    def get(self, request):
        responsavel = request.query_params.get("responsavel")

        if responsavel is None:
            return Response(
                {"erro": "Informe o parametro responsavel."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            tarefas = Tarefa.objects.listar_tarefas_colaborador(responsavel)
        except ValueError as erro:
            return Response({"erro": str(erro)}, status=status.HTTP_400_BAD_REQUEST)

        serializer = TarefaSerializer(tarefas, many=True)
        return Response(serializer.data)

# Create your views here.
