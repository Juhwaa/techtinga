from django.core.exceptions import ValidationError as ErroDjango
from rest_framework import serializers

from gestao.models import Projeto, Tarefa


class ProjetoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Projeto
        fields = "__all__"
        read_only_fields = ["id"]

    # as regras do models.py (clean) lançam erro do Django;
    # aqui viram erro 400 da API, em vez de erro 500
    def create(self, validated_data):
        try:
            return super().create(validated_data)
        except ErroDjango as erro:
            raise serializers.ValidationError(erro.message_dict)

    def update(self, instance, validated_data):
        try:
            return super().update(instance, validated_data)
        except ErroDjango as erro:
            raise serializers.ValidationError(erro.message_dict)


class TarefaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tarefa
        fields = "__all__"
        read_only_fields = ["id"]

    def create(self, validated_data):
        try:
            return super().create(validated_data)
        except ErroDjango as erro:
            raise serializers.ValidationError(erro.message_dict)

    def update(self, instance, validated_data):
        try:
            return super().update(instance, validated_data)
        except ErroDjango as erro:
            raise serializers.ValidationError(erro.message_dict)


class TarefaRelatorioSerializer(serializers.ModelSerializer):
    """
    Campos de cada tarefa no relatorio anual (somente leitura).
    """

    class Meta:
        model = Tarefa
        fields = [
            "titulo",
            "linguagem",
            "estimativa_horas",
            "horas_registradas",
            "status",
            "responsavel",
            "criacao",
            "conclusao",
        ]