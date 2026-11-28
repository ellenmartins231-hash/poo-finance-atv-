from abc import ABC, abstractmethod
from financeiro.lancamento import Lancamento


class Importador(ABC):

    @abstractmethod
    def importar(self, dados: list[dict]) -> list[Lancamento]:
        pass
