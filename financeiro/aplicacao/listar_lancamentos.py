from financeiro.aplicacao.contratos.repositorio_lancamentos import (
    RepositorioLancamentos,
)
from financeiro.dominio.lancamento import Lancamento


class ListarLancamentos:

    def __init__(self, repositorio: RepositorioLancamentos) -> None:
        self.repositorio = repositorio

    def executar(self) -> list[Lancamento]:
        return self.repositorio.listar()
