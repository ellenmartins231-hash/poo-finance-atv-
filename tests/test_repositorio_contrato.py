from datetime import date

import pytest

from financeiro.categoria import Categoria
from financeiro.lancamento import Lancamento
from financeiro.infraestrutura.repositorio_memoria import RepositorioMemoria
from financeiro.infraestrutura.repositorio_sqlite import RepositorioSQLite


@pytest.fixture(params=["memoria", "sqlite"])
def repositorio(request, tmp_path):
    if request.param == "memoria":
        instancia = RepositorioMemoria()
    else:
        instancia = RepositorioSQLite(str(tmp_path / "teste.db"))

    yield instancia

    if request.param == "sqlite":
        instancia.fechar()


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


def test_adicionar_lancamento_atribui_id(repositorio) -> None:
    lancamento = criar_lancamento("Compra", date(2026, 8, 19))

    resultado = repositorio.adicionar(lancamento)

    assert resultado.id == 1
    assert repositorio.obter(1).descricao == "Compra"


def test_adicionar_varios_lancamentos_atribui_ids(repositorio) -> None:
    primeiro = repositorio.adicionar(
        criar_lancamento("Compra", date(2026, 8, 19))
    )
    segundo = repositorio.adicionar(
        criar_lancamento("Salario", date(2026, 8, 20))
    )

    assert primeiro.id == 1
    assert segundo.id == 2


def test_obter_lancamento_inexistente(repositorio) -> None:
    assert repositorio.obter(1) is None


def test_listar_lancamentos(repositorio) -> None:
    repositorio.adicionar(
        criar_lancamento("Compra", date(2026, 8, 19))
    )
    repositorio.adicionar(
        criar_lancamento("Salario", date(2026, 8, 20))
    )

    assert len(repositorio.listar()) == 2


def test_atualizar_lancamento(repositorio) -> None:
    lancamento = repositorio.adicionar(
        criar_lancamento("Compra", date(2026, 8, 19))
    )
    lancamento.descricao = "Compra atualizada"

    repositorio.atualizar(lancamento)

    assert repositorio.obter(1).descricao == "Compra atualizada"


def test_atualizar_lancamento_inexistente(repositorio) -> None:
    lancamento = criar_lancamento("Compra", date(2026, 8, 19))

    with pytest.raises(ValueError):
        repositorio.atualizar(lancamento)


def test_listar_por_periodo(repositorio) -> None:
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
