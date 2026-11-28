import csv
from io import StringIO
from financeiro.exportadores.exportador_relatorio import ExportadorRelatorio


class ExportadorCSV(ExportadorRelatorio):

    def gerar_conteudo(self, dados: list[dict]) -> str:
        if not dados:
            return ""

        arquivo = StringIO()
        escritor = csv.DictWriter(arquivo, fieldnames=dados[0].keys())
        escritor.writeheader()
        escritor.writerows(dados)

        return arquivo.getvalue()
