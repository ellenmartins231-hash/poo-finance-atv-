from datetime import date

from financeiro.aplicacao.registrar_lancamento import RegistrarLancamento
from financeiro.aplicacao.gerar_relatorio_mensal import GerarRelatorioMensal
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
