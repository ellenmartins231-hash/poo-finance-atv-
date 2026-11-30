import logging

from financeiro.exportadores.exportador_relatorio import ExportadorRelatorio


logger = logging.getLogger(__name__)


class DecoradorExportador(ExportadorRelatorio):

    def __init__(self, exportador: ExportadorRelatorio) -> None:
        self.exportador = exportador

    def exportar(self, dados: list[dict], caminho: str) -> None:
        self.exportador.exportar(dados, caminho)

    def gerar_conteudo(self, dados: list[dict]) -> str:
        return self.exportador.gerar_conteudo(dados)


class ExportadorComLog(DecoradorExportador):

    def exportar(self, dados: list[dict], caminho: str) -> None:
        super().exportar(dados, caminho)

        logger.info(
            "Exportação concluída: %s registros em '%s' usando %s.",
            len(dados),
            caminho,
            type(self.exportador).__name__,
        )
