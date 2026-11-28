import pytest
from datetime import date
from financeiro.lancamento import Lancamento
from financeiro.importadores.importador_banco_a import ImportadorBancoA
from financeiro.importadores.importador_banco_b import ImportadorBancoB
from financeiro.importadores.criador_importador import CriadorImportador


def test_criar_importador_banco_a():
    assert isinstance(
        CriadorImportador.criar("banco_a"),
        ImportadorBancoA
    )


def test_criar_importador_banco_b():
    assert isinstance(
        CriadorImportador.criar("banco_b"),
        ImportadorBancoB
    )


def test_banco_nao_suportado():
    with pytest.raises(ValueError):
        CriadorImportador.criar("banco_c")


def test_importar_dados_banco_a():
    dados = [{
        "descricao": "Salario",
        "valor": "3000",
        "data": "2026-11-28",
        "categoria": "Renda",
        "tipo": "CREDITO",
    }]

    resultado = ImportadorBancoA().importar(dados)

    assert len(resultado) == 1
    assert resultado[0].descricao == "Salario"
    assert resultado[0].valor == 3000.0
    assert resultado[0].data == date(2026, 11, 28)
    assert resultado[0].tipo == Lancamento.CREDITO


def test_importar_dados_banco_b():
    dados = [{
        "historico": "Compra",
        "valor_movimentacao": "150",
        "data_movimentacao": "2026-11-20",
        "categoria_nome": "Compras",
        "operacao": "SAIDA",
    }]

    resultado = ImportadorBancoB().importar(dados)

    assert len(resultado) == 1
    assert resultado[0].descricao == "Compra"
    assert resultado[0].valor == 150.0
    assert resultado[0].data == date(2026, 11, 20)
    assert resultado[0].tipo == Lancamento.DEBITO


def test_importar_entrada_banco_b():
    dados = [{
        "historico": "Deposito",
        "valor_movimentacao": "500",
        "data_movimentacao": "2026-11-20",
        "categoria_nome": "Renda",
        "operacao": "ENTRADA",
    }]

    resultado = ImportadorBancoB().importar(dados)

    assert resultado[0].tipo == Lancamento.CREDITO


def test_importador_com_dados_invalidos():
    with pytest.raises(KeyError):
        ImportadorBancoA().importar([{"descricao": "Salario"}])


def test_importador_com_tipo_invalido():
    dados = [{
        "descricao": "Salario",
        "valor": "3000",
        "data": "2026-11-28",
        "categoria": "Renda",
        "tipo": "TRANSFERENCIA",
    }]

    with pytest.raises(ValueError):
        ImportadorBancoA().importar(dados)
