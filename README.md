# TaskFlow API

API REST de gerenciamento de tarefas desenvolvida com Python, FastAPI e SQLite.

## Tecnologias
- Python
- FastAPI
- SQLite
- Uvicorn
- Git

## Instalação

    python -m venv .venv
    .venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt

## Executar

    python -m uvicorn main:app --reload

## Documentação interativa

Acesse http://127.0.0.1:8000/docs

## Endpoints

| Método | Rota | Operação |
|---|---|---|
| GET | / | Verificar API |
| POST | /tarefas | Criar tarefa |
| GET | /tarefas | Listar tarefas |
| GET | /tarefas/{tarefa_id} | Buscar tarefa |
| PUT | /tarefas/{tarefa_id} | Atualizar tarefa |
| DELETE | /tarefas/{tarefa_id} | Excluir tarefa |
