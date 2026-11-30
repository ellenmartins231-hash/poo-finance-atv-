from financeiro.dominio.eventos.lancamento_registrado import LancamentoRegistrado


class AlertarValorElevado:

    def __init__(self, limite: float = 1000.0) -> None:
        self.limite = limite
        self.alertas: list[LancamentoRegistrado] = []

    def manipular(self, evento: LancamentoRegistrado) -> None:
        if evento.valor >= self.limite:
            self.alertas.append(evento)
