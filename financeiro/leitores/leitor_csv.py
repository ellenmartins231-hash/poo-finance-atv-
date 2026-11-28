import csv
from financeiro.leitores.leitor import Leitor


class LeitorCSV(Leitor):

    def ler(self, caminho: str) -> list[dict]:
        with open(caminho, mode="r", encoding="utf-8") as arquivo:
            leitor = csv.DictReader(arquivo)
            return list(leitor)
