# TechTinga

Sistema de gestão de projetos de software e suas tarefas, desenvolvido em Django 5 e Django REST Framework.
Residência Tecnológica Interna – Bolsa Futuro Digital.

## Como executar

```
python -m venv venv
venv\Scripts\activate
pip install "django==5.2.*" djangorestframework
python manage.py migrate
python manage.py createsuperuser
python manage.py importar_csv techtinga.csv
python manage.py runserver
```

## Estrutura

- Projeto: `techtinga`, app: `gestao`, banco: `banco_techtinga.sqlite3` (sqlite3)
- Modelos: `Projeto` e `Tarefa` (um projeto tem várias tarefas), disponíveis no Django Admin
- Managers (pacote `gestao/managers`): `ProjetoManager.listar_projetos_linguagem`, `TarefaManager.listar_tarefas_projeto` e `TarefaManager.listar_tarefas_colaborador`
- Importação do CSV: `python manage.py importar_csv techtinga.csv` (opção `--limpar` apaga os dados antes de importar)

## Autenticação

Todos os endpoints exigem token. Para obter o token, envie um POST com usuário e senha:

| Método | Endpoint | Corpo |
|--------|----------|-------|
| POST | `/api/token/` | `username` e `password` |

Resposta: `{"token": "..."}`. Nas demais requisições, envie o cabeçalho:

```
Authorization: Token <token>
```

## Consultas (somente GET)

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/api/consultas/projetos/?inicio=AAAA-MM-DD&fim=AAAA-MM-DD&linguagem=PYTHON` | Projetos com tarefas iniciadas no período e na linguagem informada |
| GET | `/api/consultas/projetos/<id do projeto>/tarefas/` | Tarefas do projeto, ordenadas por responsável, status e data de criação |
| GET | `/api/consultas/tarefas/?responsavel=Nome` | Tarefas do colaborador, agrupadas por status e ordenadas por data de criação |

Parâmetros ausentes ou inválidos retornam erro 400 com a mensagem `{"erro": "..."}`.

## CRUD

As permissões seguem o padrão do Django (`DjangoModelPermissions`).

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/api/projetos/` | Lista os projetos |
| POST | `/api/projetos/` | Cria um projeto |
| GET | `/api/projetos/<id>/` | Exibe um projeto |
| PUT / PATCH | `/api/projetos/<id>/` | Atualiza um projeto |
| DELETE | `/api/projetos/<id>/` | Remove um projeto |
| GET | `/api/tarefas/` | Lista as tarefas |
| POST | `/api/tarefas/` | Cria uma tarefa |
| GET | `/api/tarefas/<id>/` | Exibe uma tarefa |
| PUT / PATCH | `/api/tarefas/<id>/` | Atualiza uma tarefa |
| DELETE | `/api/tarefas/<id>/` | Remove uma tarefa |

As regras de negócio dos modelos (data da tarefa posterior ao início do projeto, projeto fechado não recebe tarefas, etc.) também valem na API e retornam erro 400.


## Relatório anual (somente GET)

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/api/relatorios/tarefas/<ano>/` | Relatório das tarefas criadas no ano informado |

Exemplo: `/api/relatorios/tarefas/2026/`. A resposta traz os projetos que têm alguma tarefa no ano e, para cada um, os totalizadores de tarefas concluídas (`DONE`) e atrasadas (`DELAYED`), com quantidade, horas estimadas, horas registradas e a lista de tarefas.