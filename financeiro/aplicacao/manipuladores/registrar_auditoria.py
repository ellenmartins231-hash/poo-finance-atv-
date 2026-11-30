from financeiro.dominio.eventos.lancamento_registrado import LancamentoRegistrado


class RegistrarAuditoria:

    def __init__(self) -> None:
        self.registros: list[LancamentoRegistrado] = []

    def manipular(self, evento: LancamentoRegistrado) -> None:
        self.registros.append(evento)
