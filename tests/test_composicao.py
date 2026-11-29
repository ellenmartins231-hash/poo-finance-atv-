import pytest

from financeiro.composicao import criar_repositorio
from financeiro.infraestrutura.repositorio_memoria import RepositorioMemoria
from financeiro.infraestrutura.repositorio_sqlite import RepositorioSQLite


def test_criar_repositorio_memoria():
    repositorio = criar_repositorio("memoria")

    assert isinstance(repositorio, RepositorioMemoria)


def test_criar_repositorio_sqlite(tmp_path):
    caminho = tmp_path / "financeiro.db"

    repositorio = criar_repositorio("sqlite", str(caminho))

    assert isinstance(repositorio, RepositorioSQLite)
    assert caminho.exists()

    repositorio.fechar()


def test_tipo_de_repositorio_invalido():
    with pytest.raises(ValueError):
        criar_repositorio("invalido")
