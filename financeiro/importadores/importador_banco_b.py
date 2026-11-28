from datetime import date
from financeiro.categoria import Categoria
from financeiro.lancamento import Lancamento
from financeiro.importadores.importador import Importador


class ImportadorBancoB(Importador):

    def importar(self, dados: list[dict]) -> list[Lancamento]:
        lancamentos = []

        for item in dados:
            categoria = Categoria(item["categoria_nome"])

            tipo = item["operacao"].upper()

            if tipo == "ENTRADA":
                tipo = Lancamento.CREDITO
            elif tipo == "SAIDA":
                tipo = Lancamento.DEBITO

            lancamento = Lancamento(
                item["historico"],
                float(item["valor_movimentacao"]),
                date.fromisoformat(item["data_movimentacao"]),
                categoria,
                tipo,
            )

            lancamentos.append(lancamento)

        return lancamentos
