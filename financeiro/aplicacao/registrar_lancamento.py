from financeiro.aplicacao.contratos.repositorio_lancamentos import (
    RepositorioLancamentos,
)
from financeiro.aplicacao.contratos.barramento_eventos import BarramentoEventos
from financeiro.dominio.lancamento import Lancamento
from financeiro.dominio.eventos.lancamento_registrado import LancamentoRegistrado


class RegistrarLancamento:

    def __init__(
        self,
        repositorio: RepositorioLancamentos,
        barramento: BarramentoEventos | None = None,
    ) -> None:
        self.repositorio = repositorio
        self.barramento = barramento

    def executar(self, lancamento: Lancamento) -> Lancamento:
        lancamento_salvo = self.repositorio.adicionar(lancamento)

        if self.barramento is not None:
            evento = LancamentoRegistrado(
                identificador=lancamento_salvo.id,
                descricao=lancamento_salvo.descricao,
                valor=lancamento_salvo.valor,
                data=lancamento_salvo.data,
                categoria=lancamento_salvo.categoria.nome,
                tipo=lancamento_salvo.tipo,
            )

            self.barramento.publicar(evento)

        return lancamento_salvo
