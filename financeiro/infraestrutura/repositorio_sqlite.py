import sqlite3
from datetime import date

from financeiro.dominio.categoria import Categoria
from financeiro.dominio.lancamento import Lancamento


class RepositorioSQLite:

    def __init__(self, caminho_banco: str) -> None:
        self.conexao = sqlite3.connect(caminho_banco)
        self.conexao.row_factory = sqlite3.Row
        self._criar_tabela()

    def _criar_tabela(self) -> None:
        self.conexao.execute("""
            CREATE TABLE IF NOT EXISTS lancamentos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                descricao TEXT NOT NULL,
                valor REAL NOT NULL,
                data TEXT NOT NULL,
                categoria TEXT NOT NULL,
                tipo TEXT NOT NULL
            )
        """)
        self.conexao.commit()

    def adicionar(self, lancamento: Lancamento) -> Lancamento:
        cursor = self.conexao.execute(
            """
            INSERT INTO lancamentos
            (descricao, valor, data, categoria, tipo)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                lancamento.descricao,
                lancamento.valor,
                lancamento.data.isoformat(),
                lancamento.categoria.nome,
                lancamento.tipo,
            ),
        )
        self.conexao.commit()
        lancamento.atribuir_id(cursor.lastrowid)
        return lancamento

    def obter(self, identificador: int) -> Lancamento | None:
        linha = self.conexao.execute(
            "SELECT * FROM lancamentos WHERE id = ?",
            (identificador,),
        ).fetchone()

        if linha is None:
            return None

        return self._converter_lancamento(linha)

    def listar(self) -> list[Lancamento]:
        linhas = self.conexao.execute(
            "SELECT * FROM lancamentos ORDER BY id"
        ).fetchall()

        return [self._converter_lancamento(linha) for linha in linhas]

    def atualizar(self, lancamento: Lancamento) -> None:
        cursor = self.conexao.execute(
            """
            UPDATE lancamentos
            SET descricao = ?, valor = ?, data = ?, categoria = ?, tipo = ?
            WHERE id = ?
            """,
            (
                lancamento.descricao,
                lancamento.valor,
                lancamento.data.isoformat(),
                lancamento.categoria.nome,
                lancamento.tipo,
                lancamento.id,
            ),
        )
        self.conexao.commit()

        if cursor.rowcount == 0:
            raise ValueError("Lançamento não encontrado")

    def listar_por_periodo(
        self,
        data_inicio: date,
        data_fim: date,
    ) -> list[Lancamento]:
        linhas = self.conexao.execute(
            """
            SELECT * FROM lancamentos
            WHERE data BETWEEN ? AND ?
            ORDER BY data, id
            """,
            (data_inicio.isoformat(), data_fim.isoformat()),
        ).fetchall()

        return [self._converter_lancamento(linha) for linha in linhas]

    def _converter_lancamento(self, linha: sqlite3.Row) -> Lancamento:
        lancamento = Lancamento(
            linha["descricao"],
            linha["valor"],
            date.fromisoformat(linha["data"]),
            Categoria(linha["categoria"]),
            linha["tipo"],
        )
        lancamento.atribuir_id(linha["id"])
        return lancamento

    def fechar(self) -> None:
        self.conexao.close()
