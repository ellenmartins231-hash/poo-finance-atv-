class ServicoImportacao:

    def __init__(self, leitor, importador, exportador) -> None:
        self.leitor = leitor
        self.importador = importador
        self.exportador = exportador

    def executar(self, caminho_entrada: str, caminho_saida: str):
        dados = self.leitor.ler(caminho_entrada)
        lancamentos = self.importador.importar(dados)

        relatorio = [
            {
                "descricao": lancamento.descricao,
                "valor": lancamento.valor,
                "data": lancamento.data.isoformat(),
                "categoria": lancamento.categoria.nome,
                "tipo": lancamento.tipo,
            }
            for lancamento in lancamentos
        ]

        self.exportador.exportar(relatorio, caminho_saida)

        return lancamentos
