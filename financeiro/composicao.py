from financeiro.leitores.criador_leitor import CriadorLeitor
from financeiro.importadores.criador_importador import CriadorImportador
from financeiro.exportadores.criador_exportador import (
    CriadorExportadorCSV,
    CriadorExportadorHTML,
)
from financeiro.aplicacao.servico_importacao import ServicoImportacao
from financeiro.infraestrutura.repositorio_memoria import RepositorioMemoria
from financeiro.infraestrutura.repositorio_sqlite import RepositorioSQLite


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


def criar_repositorio(
    tipo: str,
    caminho_banco: str = "financeiro.db",
):
    if tipo.lower() == "memoria":
        return RepositorioMemoria()

    if tipo.lower() == "sqlite":
        return RepositorioSQLite(caminho_banco)

    raise ValueError("Tipo de repositório não suportado")