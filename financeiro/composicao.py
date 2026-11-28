from financeiro.leitores.criador_leitor import CriadorLeitor
from financeiro.importadores.criador_importador import CriadorImportador
from financeiro.exportadores.criador_exportador import (
    CriadorExportadorCSV,
    CriadorExportadorHTML,
)
from financeiro.servico_importacao import ServicoImportacao


def montar_servico_importacao(
    formato: str,
    banco: str,
    formato_relatorio: str,
) -> ServicoImportacao:

    leitor = CriadorLeitor.criar(formato)
    importador = CriadorImportador.criar(banco)

    if formato_relatorio.lower() == "csv":
        exportador = CriadorExportadorCSV().criar_exportador()
    elif formato_relatorio.lower() == "html":
        exportador = CriadorExportadorHTML().criar_exportador()
    else:
        raise ValueError("Formato de relatório não suportado")

    return ServicoImportacao(leitor, importador, exportador)
