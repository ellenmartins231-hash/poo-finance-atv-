from financeiro.leitores.leitor_csv import LeitorCSV
from financeiro.leitores.leitor_json import LeitorJSON


class CriadorLeitor:

    @staticmethod
    def criar(formato: str):
        formato = formato.lower()

        if formato == "csv":
            return LeitorCSV()

        if formato == "json":
            return LeitorJSON()

        raise ValueError("Formato de arquivo não suportado")
