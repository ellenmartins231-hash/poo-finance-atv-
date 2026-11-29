from datetime import date
from typing import Protocol

from financeiro.dominio.lancamento import Lancamento


class RepositorioLancamentos(Protocol):

    def adicionar(self, lancamento: Lancamento) -> Lancamento:
        ...

    def obter(self, identificador: int) -> Lancamento | None:
        ...

    def listar(self) -> list[Lancamento]:
        ...

    def atualizar(self, lancamento: Lancamento) -> None:
        ...

    def listar_por_periodo(
        self,
        data_inicio: date,
        data_fim: date,
    ) -> list[Lancamento]:
        ...
