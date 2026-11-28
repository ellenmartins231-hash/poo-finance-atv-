from datetime import date

from financeiro.categoria import Categoria
from financeiro.lancamento import Lancamento
from financeiro.servico_importacao import ServicoImportacao
from financeiro.composicao import montar_servico_importacao


class LeitorFake:
    def ler(self, caminho):
        return [{"descricao": "Salário"}]


class ImportadorFake:
    def importar(self, dados):
        return [
            Lancamento(
                "Salário",
                2500.0,
                date(2026, 11, 28),
                Categoria("Renda"),
                Lancamento.CREDITO,
            )
        ]


class ExportadorFake:
    def __init__(self):
        self.dados_exportados = None

    def exportar(self, dados, caminho):
        self.dados_exportados = dados


def test_servico_com_colaboradores_falsos():
    leitor = LeitorFake()
    importador = ImportadorFake()
    exportador = ExportadorFake()

    servico = ServicoImportacao(leitor, importador, exportador)

    resultado = servico.executar("entrada.csv", "saida.csv")

    assert len(resultado) == 1
    assert resultado[0].descricao == "Salário"
    assert exportador.dados_exportados[0]["descricao"] == "Salário"
    assert exportador.dados_exportados[0]["valor"] == 2500.0


def test_composicao_integrada_csv_html(tmp_path):
    entrada = tmp_path / "entrada.csv"
    saida = tmp_path / "relatorio.html"

    entrada.write_text(
        "descricao,valor,data,categoria,tipo\n"
        "Salário,2500.0,2026-11-28,Renda,CREDITO\n",
        encoding="utf-8",
    )

    servico = montar_servico_importacao("csv", "banco_a", "html")
    resultado = servico.executar(str(entrada), str(saida))

    conteudo = saida.read_text(encoding="utf-8")

    assert len(resultado) == 1
    assert resultado[0].descricao == "Salário"
    assert "Salário" in conteudo
    assert "2500.0" in conteudo


def test_composicao_com_formato_invalido():
    import pytest

    with pytest.raises(ValueError):
        montar_servico_importacao("csv", "banco_a", "pdf")
