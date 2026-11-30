from datetime import date

from financeiro.dominio.eventos.lancamento_registrado import LancamentoRegistrado
from financeiro.aplicacao.manipuladores.registrar_auditoria import RegistrarAuditoria
from financeiro.aplicacao.manipuladores.alertar_valor_elevado import AlertarValorElevado


def criar_evento(valor: float) -> LancamentoRegistrado:
    return LancamentoRegistrado(
        identificador=1,
        descricao="Compra",
        valor=valor,
        data=date(2026, 11, 29),
        categoria="Alimentação",
        tipo="DEBITO",
    )


def test_auditoria_registra_lancamento_recebido() -> None:
    auditoria = RegistrarAuditoria()
    evento = criar_evento(50.0)

    auditoria.manipular(evento)

    assert auditoria.registros == [evento]


def test_alerta_registra_apenas_valores_elevados() -> None:
    alerta = AlertarValorElevado(limite=1000.0)

    alerta.manipular(criar_evento(500.0))
    evento_elevado = criar_evento(1500.0)
    alerta.manipular(evento_elevado)

    assert alerta.alertas == [evento_elevado]
