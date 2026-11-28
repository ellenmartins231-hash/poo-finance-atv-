import pytest
from financeiro.exportadores.exportador_csv import ExportadorCSV
from financeiro.exportadores.exportador_html import ExportadorHTML
from financeiro.exportadores.criador_exportador import (
    CriadorExportadorCSV,
    CriadorExportadorHTML,
)


DADOS = [
    {
        "descricao": "Salario",
        "valor": 3000,
        "categoria": "Renda",
        "tipo": "CREDITO",
    },
    {
        "descricao": "Aluguel",
        "valor": 1000,
        "categoria": "Moradia",
        "tipo": "DEBITO",
    },
]


def test_criar_exportador_csv():
    criador = CriadorExportadorCSV()
    assert isinstance(criador.criar_exportador(), ExportadorCSV)


def test_criar_exportador_html():
    criador = CriadorExportadorHTML()
    assert isinstance(criador.criar_exportador(), ExportadorHTML)


def test_exportar_csv(tmp_path):
    caminho = tmp_path / "relatorio.csv"

    CriadorExportadorCSV().exportar(DADOS, str(caminho))

    conteudo = caminho.read_text(encoding="utf-8")

    assert "descricao,valor,categoria,tipo" in conteudo
    assert "Salario,3000,Renda,CREDITO" in conteudo


def test_exportar_html(tmp_path):
    caminho = tmp_path / "relatorio.html"

    CriadorExportadorHTML().exportar(DADOS, str(caminho))

    conteudo = caminho.read_text(encoding="utf-8")

    assert "<table>" in conteudo
    assert "Salario" in conteudo
    assert "Aluguel" in conteudo


def test_exportar_csv_sem_dados(tmp_path):
    caminho = tmp_path / "vazio.csv"

    ExportadorCSV().exportar([], str(caminho))

    assert caminho.read_text(encoding="utf-8") == ""


def test_exportar_html_sem_dados(tmp_path):
    caminho = tmp_path / "vazio.html"

    ExportadorHTML().exportar([], str(caminho))

    assert "<table></table>" in caminho.read_text(encoding="utf-8")


def test_erro_ao_exportar_em_diretorio_inexistente():
    with pytest.raises(FileNotFoundError):
        ExportadorCSV().exportar(DADOS, "diretorio_inexistente/relatorio.csv")
