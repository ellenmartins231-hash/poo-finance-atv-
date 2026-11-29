from datetime import date
from financeiro.dominio.categoria import Categoria


class Lancamento:

    CREDITO = "CREDITO"
    DEBITO = "DEBITO"

    def __init__(
        self,
        descricao: str,
        valor: float,
        data: date,
        categoria: Categoria,
        tipo: str,
    ) -> None:
        if not descricao.strip():
            raise ValueError("A descrição é obrigatória")

        if valor <= 0:
            raise ValueError("O valor deve ser positivo")

        if tipo not in (self.CREDITO, self.DEBITO):
            raise ValueError("Tipo deve ser CREDITO ou DEBITO")

        self._id = None
        self.descricao = descricao
        self.valor = valor
        self.data = data
        self.categoria = categoria
        self.tipo = tipo

    @property
    def id(self):
        return self._id

    def atribuir_id(self, identificador: int) -> None:
        if identificador <= 0:
            raise ValueError("O ID deve ser positivo")

        if self._id is not None:
            raise ValueError("O ID já foi atribuído")

        self._id = identificador