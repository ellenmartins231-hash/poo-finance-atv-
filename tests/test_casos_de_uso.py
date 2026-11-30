from datetime import date

from financeiro.aplicacao.registrar_lancamento import RegistrarLancamento
from financeiro.aplicacao.gerar_relatorio_mensal import GerarRelatorioMensal
from financeiro.composicao import montar_barramento_eventos
from financeiro.dominio.categoria import Categoria
from financeiro.dominio.lancamento import Lancamento
from financeiro.infraestrutura.repositorio_memoria import RepositorioMemoria


def criar_lancamento(
    descricao: str,
    valor: float,
    data_lancamento: date,
    tipo: str,
) -> Lancamento:
    return Lancamento(
        descricao,
        valor,
        data_lancamento,
        Categoria("Geral"),
        tipo,
    )


def test_registrar_lancamento():
    repositorio = RepositorioMemoria()
    caso_de_uso = RegistrarLancamento(repositorio)
    lancamento = criar_lancamento(
        "Compra",
        100.0,
        date(2026, 8, 10),
        Lancamento.DEBITO,
    )

    resultado = caso_de_uso.executar(lancamento)

    assert resultado.id == 1
    assert repositorio.obter(1) is lancamento


def test_gerar_relatorio_mensal():
    repositorio = RepositorioMemoria()
    caso_de_uso = GerarRelatorioMensal(repositorio)

    repositorio.adicionar(
        criar_lancamento(
            "Salário",
            3000.0,
            date(2026, 8, 5),
            Lancamento.CREDITO,
        )
    )
    repositorio.adicionar(
        criar_lancamento(
            "Aluguel",
            1000.0,
            date(2026, 8, 10),
            Lancamento.DEBITO,
        )
    )
    repositorio.adicionar(
        criar_lancamento(
            "Conta de luz",
            200.0,
            date(2026, 9, 5),
            Lancamento.DEBITO,
        )
    )

    resultado = caso_de_uso.executar(2026, 8)

    assert resultado.data_inicio == date(2026, 8, 1)
    assert resultado.data_fim == date(2026, 8, 31)
    assert len(resultado.lancamentos) == 2
    assert resultado.total_creditos() == 3000.0
    assert resultado.total_debitos() == 1000.0
    assert resultado.saldo() == 2000.0

def test_registrar_lancamento_publica_evento_apos_persistir():
    repositorio = RepositorioMemoria()
    barramento, auditoria, alerta = montar_barramento_eventos()
    caso_de_uso = RegistrarLancamento(repositorio, barramento)

    lancamento = criar_lancamento(
        "Compra de equipamento",
        1500.0,
        date(2026, 11, 29),
        Lancamento.DEBITO,
    )

    resultado = caso_de_uso.executar(lancamento)

    assert resultado.id == 1
    assert repositorio.obter(1) is lancamento
    assert len(auditoria.registros) == 1
    assert auditoria.registros[0].identificador == resultado.id
    assert len(alerta.alertas) == 1
    assert alerta.alertas[0].valor == 1500.0


def test_listar_lancamentos():
    from financeiro.aplicacao.listar_lancamentos import ListarLancamentos

    repositorio = RepositorioMemoria()
    caso_de_uso = ListarLancamentos(repositorio)

    primeiro = criar_lancamento(
        "Salário",
        3000.0,
        date(2026, 11, 5),
        Lancamento.CREDITO,
    )
    segundo = criar_lancamento(
        "Aluguel",
        1000.0,
        date(2026, 11, 10),
        Lancamento.DEBITO,
    )

    repositorio.adicionar(primeiro)
    repositorio.adicionar(segundo)

    resultado = caso_de_uso.executar()

    assert len(resultado) == 2
    assert resultado[0].descricao == "Salário"
    assert resultado[1].descricao == "Aluguel"
