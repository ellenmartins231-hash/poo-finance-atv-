import json
from financeiro.leitores.leitor import Leitor


class LeitorJSON(Leitor):

    def ler(self, caminho: str) -> list[dict]:
        with open(caminho, mode="r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
