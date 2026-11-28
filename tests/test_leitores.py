import json
import pytest
from financeiro.leitores.leitor_csv import LeitorCSV
from financeiro.leitores.leitor_json import LeitorJSON
from financeiro.leitores.criador_leitor import CriadorLeitor


def test_criar_leitor_csv():
    leitor = CriadorLeitor.criar("csv")
    assert isinstance(leitor, LeitorCSV)


def test_criar_leitor_json():
    leitor = CriadorLeitor.criar("json")
    assert isinstance(leitor, LeitorJSON)


def test_formato_nao_suportado():
    with pytest.raises(ValueError):
        CriadorLeitor.criar("xml")


def test_ler_arquivo_csv(tmp_path):
    arquivo = tmp_path / "lancamentos.csv"
    arquivo.write_text(
        "descricao,valor,data,categoria,tipo\n"
        "Salario,3000,2026-11-28,Renda,CREDITO\n",
        encoding="utf-8"
    )

    dados = LeitorCSV().ler(str(arquivo))

    assert len(dados) == 1
    assert dados[0]["descricao"] == "Salario"
    assert dados[0]["valor"] == "3000"


def test_ler_arquivo_json(tmp_path):
    arquivo = tmp_path / "lancamentos.json"
    dados = [
        {
            "descricao": "Salario",
            "valor": 3000,
            "data": "2026-11-28",
            "categoria": "Renda",
            "tipo": "CREDITO"
        }
    ]
    arquivo.write_text(json.dumps(dados), encoding="utf-8")

    resultado = LeitorJSON().ler(str(arquivo))

    assert resultado == dados


def test_erro_ao_ler_arquivo_inexistente():
    with pytest.raises(FileNotFoundError):
        LeitorCSV().ler("arquivo_inexistente.csv")
