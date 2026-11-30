from datetime import date

from financeiro.aplicacao.registrar_lancamento import RegistrarLancamento
from financeiro.aplicacao.gerar_relatorio_mensal import GerarRelatorioMensal
from financeiro.composicao import criar_repositorio, montar_barramento_eventos
from financeiro.dominio.categoria import Categoria
from financeiro.dominio.lancamento import Lancamento
from financeiro.aplicacao.listar_lancamentos import ListarLancamentos

def cadastrar_lancamento(caso_de_uso: RegistrarLancamento) -> None:
    print("\n--- NOVO LANÇAMENTO ---")

    descricao = input("Descrição: ")
    valor = float(input("Valor: R$ "))
    data_lancamento = date.fromisoformat(input("Data (AAAA-MM-DD): "))
    categoria = input("Categoria: ")
    tipo = input("Tipo (CREDITO/DEBITO): ").strip().upper()

    lancamento = Lancamento(
        descricao,
        valor,
        data_lancamento,
        Categoria(categoria),
        tipo,
    )

    resultado = caso_de_uso.executar(lancamento)

    print(f"\nLançamento registrado com sucesso! ID: {resultado.id}")


def listar_lancamentos(caso_de_uso: ListarLancamentos) -> None:
    print("\n--- LANÇAMENTOS REGISTRADOS ---")

    lancamentos = caso_de_uso.executar()

    if not lancamentos:
        print("Nenhum lançamento encontrado.")
        return

    for lancamento in lancamentos:
        print(
            f"ID: {lancamento.id} | "
            f"{lancamento.data} | "
            f"{lancamento.descricao} | "
            f"R$ {lancamento.valor:.2f} | "
            f"{lancamento.tipo} | "
            f"{lancamento.categoria.nome}"
        )


def gerar_relatorio(caso_de_uso: GerarRelatorioMensal) -> None:
    print("\n--- RELATÓRIO MENSAL ---")

    ano = int(input("Ano: "))
    mes = int(input("Mês: "))

    fechamento = caso_de_uso.executar(ano, mes)

    print(f"\nPeríodo: {fechamento.data_inicio} até {fechamento.data_fim}")
    print(f"Total de créditos: R$ {fechamento.total_creditos():.2f}")
    print(f"Total de débitos: R$ {fechamento.total_debitos():.2f}")
    print(f"Saldo: R$ {fechamento.saldo():.2f}")


def main() -> None:
    repositorio = criar_repositorio("sqlite", "financeiro.db")
    barramento, auditoria, alertas = montar_barramento_eventos()

    registrar = RegistrarLancamento(repositorio, barramento)
    relatorio = GerarRelatorioMensal(repositorio)
    listar = ListarLancamentos(repositorio)
    try:
        while True:
            print("\n===== SISTEMA FINANCEIRO =====")
            print("1 - Cadastrar lançamento")
            print("2 - Listar lançamentos")
            print("3 - Gerar relatório mensal")
            print("0 - Sair")

            opcao = input("Escolha uma opção: ").strip()

            try:
                if opcao == "1":
                    cadastrar_lancamento(registrar)

                    print(f"Registros de auditoria: {len(auditoria.registros)}")
                    print(f"Alertas de valor elevado: {len(alertas.alertas)}")

                elif opcao == "2":
                    listar_lancamentos(listar)

                elif opcao == "3":
                    gerar_relatorio(relatorio)

                elif opcao == "0":
                    print("Encerrando o sistema.")
                    break

                else:
                    print("Opção inválida.")

            except (ValueError, TypeError) as erro:
                print(f"Não foi possível realizar a operação: {erro}")

    finally:
        repositorio.fechar()


if __name__ == "__main__":
    main()
