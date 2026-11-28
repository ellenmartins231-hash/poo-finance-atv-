from datetime import date
from financeiro.categoria import Categoria
from financeiro.lancamento import Lancamento
from financeiro.importadores.importador import Importador


class ImportadorBancoA(Importador):

    def importar(self, dados: list[dict]) -> list[Lancamento]:
        lancamentos = []

        for item in dados:
            categoria = Categoria(item["categoria"])

            lancamento = Lancamento(
                item["descricao"],
                float(item["valor"]),
                date.fromisoformat(item["data"]),
                categoria,
                item["tipo"].upper(),
            )

            lancamentos.append(lancamento)

        return lancamentos
