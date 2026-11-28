from abc import ABC, abstractmethod


class ExportadorRelatorio(ABC):

    def exportar(self, dados: list[dict], caminho: str) -> None:
        conteudo = self.gerar_conteudo(dados)

        with open(caminho, "w", encoding="utf-8") as arquivo:
            arquivo.write(conteudo)

    @abstractmethod
    def gerar_conteudo(self, dados: list[dict]) -> str:
        pass
