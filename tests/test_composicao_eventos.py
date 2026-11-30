from datetime import date

from financeiro.composicao import montar_barramento_eventos
from financeiro.dominio.eventos.lancamento_registrado import LancamentoRegistrado


def test_composicao_conecta_os_dois_manipuladores() -> None:
    barramento, auditoria, alerta = montar_barramento_eventos()

    evento = LancamentoRegistrado(
        identificador=1,
        descricao="Compra de equipamento",
        valor=1500.0,
        data=date(2026, 11, 29),
        categoria="Equipamentos",
        tipo="DEBITO",
    )

    barramento.publicar(evento)

    assert auditoria.registros == [evento]
    assert alerta.alertas == [evento]
