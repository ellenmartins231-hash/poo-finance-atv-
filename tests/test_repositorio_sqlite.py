from datetime import date

import pytest

from financeiro.categoria import Categoria
from financeiro.lancamento import Lancamento
from financeiro.infraestrutura.repositorio_sqlite import RepositorioSQLite


def criar_lancamento(
    descricao: str,
    data: date,
) -> Lancamento:
    return Lancamento(
        descricao,
        100.0,
        data,
        Categoria("Geral"),
        Lancamento.DEBITO,
    )


class TestRepositorioSQLite:

    def test_adicionar_lancamento_atribui_id(self, tmp_path) -> None:
        repositorio = RepositorioSQLite(str(tmp_path / "teste.db"))
        lancamento = criar_lancamento("Compra", date(2026, 8, 19))

        resultado = repositorio.adicionar(lancamento)

        assert resultado.id == 1
        assert repositorio.obter(1).descricao == "Compra"
        repositorio.fechar()

    def test_adicionar_varios_lancamentos_atribui_ids(self, tmp_path) -> None:
        repositorio = RepositorioSQLite(str(tmp_path / "teste.db"))

        primeiro = repositorio.adicionar(
            criar_lancamento("Compra", date(2026, 8, 19))
        )
        segundo = repositorio.adicionar(
            criar_lancamento("Salario", date(2026, 8, 20))
        )

        assert primeiro.id == 1
        assert segundo.id == 2
        repositorio.fechar()

    def test_obter_lancamento_inexistente(self, tmp_path) -> None:
        repositorio = RepositorioSQLite(str(tmp_path / "teste.db"))

        assert repositorio.obter(1) is None
        repositorio.fechar()

    def test_listar_lancamentos(self, tmp_path) -> None:
        repositorio = RepositorioSQLite(str(tmp_path / "teste.db"))
        repositorio.adicionar(
            criar_lancamento("Compra", date(2026, 8, 19))
        )
        repositorio.adicionar(
            criar_lancamento("Salario", date(2026, 8, 20))
        )

        resultado = repositorio.listar()

        assert len(resultado) == 2
        repositorio.fechar()

    def test_atualizar_lancamento(self, tmp_path) -> None:
        repositorio = RepositorioSQLite(str(tmp_path / "teste.db"))
        lancamento = repositorio.adicionar(
            criar_lancamento("Compra", date(2026, 8, 19))
        )
        lancamento.descricao = "Compra atualizada"

        repositorio.atualizar(lancamento)

        assert repositorio.obter(1).descricao == "Compra atualizada"
        repositorio.fechar()

    def test_atualizar_lancamento_inexistente(self, tmp_path) -> None:
        repositorio = RepositorioSQLite(str(tmp_path / "teste.db"))
        lancamento = criar_lancamento("Compra", date(2026, 8, 19))

        with pytest.raises(ValueError):
            repositorio.atualizar(lancamento)

        repositorio.fechar()

    def test_listar_por_periodo(self, tmp_path) -> None:
        repositorio = RepositorioSQLite(str(tmp_path / "teste.db"))
        repositorio.adicionar(
            criar_lancamento("Compra", date(2026, 8, 10))
        )
        repositorio.adicionar(
            criar_lancamento("Salario", date(2026, 8, 20))
        )
        repositorio.adicionar(
            criar_lancamento("Conta", date(2026, 9, 5))
        )

        resultado = repositorio.listar_por_periodo(
            date(2026, 8, 1),
            date(2026, 8, 31),
        )

        assert len(resultado) == 2
        repositorio.fechar()

    def test_dados_continuam_salvos_apos_reabrir_banco(self, tmp_path) -> None:
        caminho = str(tmp_path / "persistencia.db")

        repositorio = RepositorioSQLite(caminho)
        repositorio.adicionar(
            criar_lancamento("Compra", date(2026, 8, 19))
        )
        repositorio.fechar()

        novo_repositorio = RepositorioSQLite(caminho)
        resultado = novo_repositorio.obter(1)

        assert resultado is not None
        assert resultado.descricao == "Compra"
        assert resultado.id == 1
        novo_repositorio.fechar()
