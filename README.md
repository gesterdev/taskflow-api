
# TaskFlow API

API REST para gerenciamento de tarefas, desenvolvida com Python, FastAPI e SQLite.

O sistema permite cadastrar, consultar, atualizar e excluir tarefas por meio de requisições HTTP.

## Tecnologias utilizadas

- Python
- FastAPI
- SQLite
- Uvicorn
- Git e GitHub

## Funcionalidades

- Cadastro de tarefas
- Listagem de tarefas
- Consulta de tarefas por identificador
- Atualização de tarefas
- Exclusão de tarefas
- Armazenamento persistente em banco de dados SQLite

## Estrutura do projeto

```text
taskflow-api/
├── main.py
├── database.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Instalação

Clone o repositório:

```bash
git clone https://github.com/gesterdev/taskflow-api.git
cd taskflow-api
```

Crie o ambiente virtual:

```bash
python -m venv .venv
```

Ative o ambiente no Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Instale as dependências:

```bash
python -m pip install -r requirements.txt
```

## Executando a aplicação

```bash
python -m uvicorn main:app --reload
```

API local: `http://127.0.0.1:8000`

## Documentação interativa

`http://127.0.0.1:8000/docs`

## Endpoints

| Método | Rota | Descrição |
|---|---|---|
| GET | / | Verificar funcionamento |
| POST | /tarefas | Cadastrar tarefa |
| GET | /tarefas | Listar tarefas |
| GET | /tarefas/{tarefa_id} | Consultar tarefa |
| PUT | /tarefas/{tarefa_id} | Atualizar tarefa |
| DELETE | /tarefas/{tarefa_id} | Excluir tarefa |

## Exemplo de cadastro

Requisição POST `/tarefas`:

```json
{
  "titulo": "Estudar Python",
  "descricao": "Desenvolver uma API REST",
  "concluida": false
}
```

## Banco de dados

O projeto utiliza SQLite para armazenar as tarefas. A conexão e as operações com o banco estão organizadas no arquivo `database.py`.

## Autora

Desenvolvido por [gesterdev](https://github.com/gesterdev).

