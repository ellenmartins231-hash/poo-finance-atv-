from datetime import date

from financeiro.dominio.lancamento import Lancamento


class RepositorioMemoria:

    def __init__(self) -> None:
        self.lancamentos: dict[int, Lancamento] = {}
        self.proximo_id = 1

    def adicionar(self, lancamento: Lancamento) -> Lancamento:
        lancamento.atribuir_id(self.proximo_id)
        self.lancamentos[self.proximo_id] = lancamento
        self.proximo_id += 1
        return lancamento

    def obter(self, identificador: int) -> Lancamento | None:
        return self.lancamentos.get(identificador)

    def listar(self) -> list[Lancamento]:
        return list(self.lancamentos.values())

    def atualizar(self, lancamento: Lancamento) -> None:
        if lancamento.id not in self.lancamentos:
            raise ValueError("Lançamento não encontrado")

        self.lancamentos[lancamento.id] = lancamento

    def listar_por_periodo(
        self,
        data_inicio: date,
        data_fim: date,
    ) -> list[Lancamento]:
        return [
            lancamento
            for lancamento in self.lancamentos.values()
            if data_inicio <= lancamento.data <= data_fim
        ]
