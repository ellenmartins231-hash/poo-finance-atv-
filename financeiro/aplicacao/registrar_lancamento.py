from financeiro.aplicacao.contratos.repositorio_lancamentos import (
    RepositorioLancamentos,
)
from financeiro.dominio.lancamento import Lancamento


class RegistrarLancamento:

    def __init__(self, repositorio: RepositorioLancamentos) -> None:
        self.repositorio = repositorio

    def executar(self, lancamento: Lancamento) -> Lancamento:
        return self.repositorio.adicionar(lancamento)
