from datetime import date
from calendar import monthrange

from financeiro.aplicacao.contratos.repositorio_lancamentos import (
    RepositorioLancamentos,
)
from financeiro.dominio.fechamento import Fechamento


class GerarRelatorioMensal:

    def __init__(self, repositorio: RepositorioLancamentos) -> None:
        self.repositorio = repositorio

    def executar(self, ano: int, mes: int) -> Fechamento:
        ultimo_dia = monthrange(ano, mes)[1]

        data_inicio = date(ano, mes, 1)
        data_fim = date(ano, mes, ultimo_dia)

        lancamentos = self.repositorio.listar_por_periodo(
            data_inicio,
            data_fim,
        )

        return Fechamento(data_inicio, data_fim, lancamentos)
