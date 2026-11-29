from datetime import date

import pytest

from financeiro.categoria import Categoria
from financeiro.lancamento import Lancamento
from financeiro.infraestrutura.repositorio_memoria import RepositorioMemoria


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


class TestRepositorioMemoria:

    def test_adicionar_lancamento_atribui_id(self) -> None:
        repositorio = RepositorioMemoria()
        lancamento = criar_lancamento("Compra", date(2026, 8, 19))

        resultado = repositorio.adicionar(lancamento)

        assert resultado.id == 1
        assert repositorio.obter(1) is lancamento

    def test_adicionar_varios_lancamentos_atribui_ids_diferentes(self) -> None:
        repositorio = RepositorioMemoria()

        primeiro = repositorio.adicionar(
            criar_lancamento("Compra", date(2026, 8, 19))
        )
        segundo = repositorio.adicionar(
            criar_lancamento("Salario", date(2026, 8, 20))
        )

        assert primeiro.id == 1
        assert segundo.id == 2

    def test_obter_lancamento_inexistente(self) -> None:
        repositorio = RepositorioMemoria()

        assert repositorio.obter(1) is None

    def test_listar_lancamentos(self) -> None:
        repositorio = RepositorioMemoria()
        repositorio.adicionar(
            criar_lancamento("Compra", date(2026, 8, 19))
        )
        repositorio.adicionar(
            criar_lancamento("Salario", date(2026, 8, 20))
        )

        resultado = repositorio.listar()

        assert len(resultado) == 2

    def test_atualizar_lancamento(self) -> None:
        repositorio = RepositorioMemoria()
        lancamento = repositorio.adicionar(
            criar_lancamento("Compra", date(2026, 8, 19))
        )
        lancamento.descricao = "Compra atualizada"

        repositorio.atualizar(lancamento)

        assert repositorio.obter(1).descricao == "Compra atualizada"

    def test_atualizar_lancamento_inexistente(self) -> None:
        repositorio = RepositorioMemoria()
        lancamento = criar_lancamento("Compra", date(2026, 8, 19))

        with pytest.raises(ValueError):
            repositorio.atualizar(lancamento)

    def test_listar_por_periodo(self) -> None:
        repositorio = RepositorioMemoria()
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
        assert all(
            date(2026, 8, 1) <= lancamento.data <= date(2026, 8, 31)
            for lancamento in resultado
        )
