from collections import defaultdict
from typing import Callable, Any

from financeiro.aplicacao.contratos.barramento_eventos import BarramentoEventos


class BarramentoEmMemoria(BarramentoEventos):

    def __init__(self) -> None:
        self._manipuladores: dict[type, list[Callable[[Any], None]]] = defaultdict(list)

    def inscrever(
        self,
        tipo_evento: type,
        manipulador: Callable[[Any], None],
    ) -> None:
        self._manipuladores[tipo_evento].append(manipulador)

    def publicar(self, evento: Any) -> None:
        tipo_evento = type(evento)

        for manipulador in self._manipuladores[tipo_evento]:
            manipulador(evento)
