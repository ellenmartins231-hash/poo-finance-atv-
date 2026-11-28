from html import escape
from financeiro.exportadores.exportador_relatorio import ExportadorRelatorio


class ExportadorHTML(ExportadorRelatorio):

    def gerar_conteudo(self, dados: list[dict]) -> str:
        if not dados:
            return "<html><body><table></table></body></html>"

        colunas = dados[0].keys()

        cabecalho = "".join(
            f"<th>{escape(str(coluna))}</th>"
            for coluna in colunas
        )

        linhas = ""

        for item in dados:
            celulas = "".join(
                f"<td>{escape(str(item[coluna]))}</td>"
                for coluna in colunas
            )
            linhas += f"<tr>{celulas}</tr>"

        return (
            "<html><body><table>"
            f"<thead><tr>{cabecalho}</tr></thead>"
            f"<tbody>{linhas}</tbody>"
            "</table></body></html>"
        )
