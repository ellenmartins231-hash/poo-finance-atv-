from financeiro.importadores.importador_banco_a import ImportadorBancoA
from financeiro.importadores.importador_banco_b import ImportadorBancoB


class CriadorImportador:

    @staticmethod
    def criar(banco: str):
        banco = banco.lower()

        if banco == "banco_a":
            return ImportadorBancoA()

        if banco == "banco_b":
            return ImportadorBancoB()

        raise ValueError("Banco não suportado")
