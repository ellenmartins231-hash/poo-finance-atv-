from typing import Protocol, Callable, Any


class BarramentoEventos(Protocol):

    def inscrever(
        self,
        tipo_evento: type,
        manipulador: Callable[[Any], None],
    ) -> None:
        ...

    def publicar(self, evento: Any) -> None:
        ...
