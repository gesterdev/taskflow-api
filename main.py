from fastapi import FastAPI, HTTPException, Response, status
from pydantic import BaseModel, Field

from database import conectar, criar_tabela


app = FastAPI(
    title="TaskFlow API",
    description="API REST para gerenciamento de tarefas",
    version="1.0.0"
)

criar_tabela()


class TarefaEntrada(BaseModel):
    titulo: str = Field(min_length=3, max_length=100)
    descricao: str | None = None
    concluida: bool = False


class TarefaSaida(BaseModel):
    id: int
    titulo: str
    descricao: str | None
    concluida: bool


def formatar_tarefa(registro):
    tarefa = dict(registro)
    tarefa["concluida"] = bool(tarefa["concluida"])
    return tarefa


@app.get("/")
def inicio():
    return {
        "mensagem": "Bem-vindo à TaskFlow API!",
        "status": "online"
    }


@app.post(
    "/tarefas",
    response_model=TarefaSaida,
    status_code=status.HTTP_201_CREATED
)
def criar_tarefa(tarefa: TarefaEntrada):
    with conectar() as conexao:
        cursor = conexao.execute(
            """
            INSERT INTO tarefas (titulo, descricao, concluida)
            VALUES (?, ?, ?)
            """,
            (tarefa.titulo, tarefa.descricao, int(tarefa.concluida))
        )
        conexao.commit()

        registro = conexao.execute(
            "SELECT * FROM tarefas WHERE id = ?",
            (cursor.lastrowid,)
        ).fetchone()

    return formatar_tarefa(registro)


@app.get("/tarefas", response_model=list[TarefaSaida])
def listar_tarefas():
    with conectar() as conexao:
        registros = conexao.execute(
            "SELECT * FROM tarefas ORDER BY id"
        ).fetchall()

    return [formatar_tarefa(registro) for registro in registros]


@app.get("/tarefas/{tarefa_id}", response_model=TarefaSaida)
def buscar_tarefa(tarefa_id: int):
    with conectar() as conexao:
        registro = conexao.execute(
            "SELECT * FROM tarefas WHERE id = ?",
            (tarefa_id,)
        ).fetchone()

    if registro is None:
        raise HTTPException(
            status_code=404,
            detail="Tarefa não encontrada"
        )

    return formatar_tarefa(registro)


@app.put("/tarefas/{tarefa_id}", response_model=TarefaSaida)
def atualizar_tarefa(tarefa_id: int, tarefa: TarefaEntrada):
    with conectar() as conexao:
        registro = conexao.execute(
            "SELECT id FROM tarefas WHERE id = ?",
            (tarefa_id,)
        ).fetchone()

        if registro is None:
            raise HTTPException(
                status_code=404,
                detail="Tarefa não encontrada"
            )

        conexao.execute(
            """
            UPDATE tarefas
            SET titulo = ?, descricao = ?, concluida = ?
            WHERE id = ?
            """,
            (
                tarefa.titulo,
                tarefa.descricao,
                int(tarefa.concluida),
                tarefa_id
            )
        )
        conexao.commit()

        atualizado = conexao.execute(
            "SELECT * FROM tarefas WHERE id = ?",
            (tarefa_id,)
        ).fetchone()

    return formatar_tarefa(atualizado)


@app.delete(
    "/tarefas/{tarefa_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def excluir_tarefa(tarefa_id: int):
    with conectar() as conexao:
        registro = conexao.execute(
            "SELECT id FROM tarefas WHERE id = ?",
            (tarefa_id,)
        ).fetchone()

        if registro is None:
            raise HTTPException(
                status_code=404,
                detail="Tarefa não encontrada"
            )

        conexao.execute(
            "DELETE FROM tarefas WHERE id = ?",
            (tarefa_id,)
        )
        conexao.commit()

    return Response(status_code=status.HTTP_204_NO_CONTENT)
