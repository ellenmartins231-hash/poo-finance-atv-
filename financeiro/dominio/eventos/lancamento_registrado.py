from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class LancamentoRegistrado:
    identificador: int
    descricao: str
    valor: float
    data: date
    categoria: str
    tipo: str
