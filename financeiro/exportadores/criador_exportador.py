from abc import ABC, abstractmethod
from financeiro.exportadores.exportador_relatorio import ExportadorRelatorio
from financeiro.exportadores.exportador_csv import ExportadorCSV
from financeiro.exportadores.exportador_html import ExportadorHTML


class CriadorExportador(ABC):

    @abstractmethod
    def criar_exportador(self) -> ExportadorRelatorio:
        pass

    def exportar(self, dados: list[dict], caminho: str) -> None:
        exportador = self.criar_exportador()
        exportador.exportar(dados, caminho)


class CriadorExportadorCSV(CriadorExportador):

    def criar_exportador(self) -> ExportadorRelatorio:
        return ExportadorCSV()


class CriadorExportadorHTML(CriadorExportador):

    def criar_exportador(self) -> ExportadorRelatorio:
        return ExportadorHTML()
