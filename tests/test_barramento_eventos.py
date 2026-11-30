from datetime import date

import pytest

from financeiro.dominio.eventos.lancamento_registrado import LancamentoRegistrado
from financeiro.infraestrutura.eventos.barramento_em_memoria import BarramentoEmMemoria


def criar_evento() -> LancamentoRegistrado:
    return LancamentoRegistrado(
        identificador=1,
        descricao="Compra",
        valor=50.0,
        data=date(2026, 11, 29),
        categoria="Alimentação",
        tipo="DEBITO",
    )


def test_barramento_publica_evento_para_manipulador_inscrito() -> None:
    barramento = BarramentoEmMemoria()
    eventos_recebidos = []

    def registrar_evento(evento: LancamentoRegistrado) -> None:
        eventos_recebidos.append(evento)

    barramento.inscrever(LancamentoRegistrado, registrar_evento)

    evento = criar_evento()

    barramento.publicar(evento)

    assert eventos_recebidos == [evento]


def test_barramento_nao_chama_manipulador_de_outro_tipo() -> None:
    barramento = BarramentoEmMemoria()
    eventos_recebidos = []

    barramento.inscrever(str, eventos_recebidos.append)

    evento = criar_evento()

    barramento.publicar(evento)

    assert eventos_recebidos == []


def test_barramento_propaga_falha_e_interrompe_proximos_manipuladores() -> None:
    barramento = BarramentoEmMemoria()
    chamadas = []

    def manipulador_com_falha(evento: LancamentoRegistrado) -> None:
        raise RuntimeError("Falha no manipulador")

    def segundo_manipulador(evento: LancamentoRegistrado) -> None:
        chamadas.append(evento)

    barramento.inscrever(LancamentoRegistrado, manipulador_com_falha)
    barramento.inscrever(LancamentoRegistrado, segundo_manipulador)

    with pytest.raises(RuntimeError, match="Falha no manipulador"):
        barramento.publicar(criar_evento())

    assert chamadas == []


def test_evento_lancamento_registrado_e_imutavel() -> None:
    evento = criar_evento()

    with pytest.raises(AttributeError):
        evento.valor = 200.0
