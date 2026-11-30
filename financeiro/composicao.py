from financeiro.leitores.criador_leitor import CriadorLeitor
from financeiro.importadores.criador_importador import CriadorImportador
from financeiro.exportadores.exportador_com_log import ExportadorComLog
from financeiro.exportadores.criador_exportador import (
    CriadorExportadorCSV,
    CriadorExportadorHTML,
)
from financeiro.aplicacao.servico_importacao import ServicoImportacao
from financeiro.infraestrutura.repositorio_memoria import RepositorioMemoria
from financeiro.infraestrutura.repositorio_sqlite import RepositorioSQLite
from financeiro.infraestrutura.eventos.barramento_em_memoria import BarramentoEmMemoria
from financeiro.aplicacao.manipuladores.registrar_auditoria import RegistrarAuditoria
from financeiro.aplicacao.manipuladores.alertar_valor_elevado import AlertarValorElevado
from financeiro.dominio.eventos.lancamento_registrado import LancamentoRegistrado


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
   
    exportador = ExportadorComLog(exportador)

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


def montar_barramento_eventos():
    barramento = BarramentoEmMemoria()

    auditoria = RegistrarAuditoria()
    alerta = AlertarValorElevado()

    barramento.inscrever(LancamentoRegistrado, auditoria.manipular)
    barramento.inscrever(LancamentoRegistrado, alerta.manipular)

    return barramento, auditoria, alerta
