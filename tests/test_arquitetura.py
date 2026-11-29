import ast
from pathlib import Path


PASTA_FINANCEIRO = Path(__file__).parent.parent / "financeiro"


def obter_imports(pasta: Path) -> list[str]:
    imports = []

    for arquivo in pasta.rglob("*.py"):
        arvore = ast.parse(arquivo.read_text())

        for no in ast.walk(arvore):
            if isinstance(no, ast.Import):
                imports.extend(item.name for item in no.names)

            elif isinstance(no, ast.ImportFrom) and no.module:
                imports.append(no.module)

    return imports


def test_dominio_nao_depende_de_aplicacao_ou_infraestrutura():
    imports = obter_imports(PASTA_FINANCEIRO / "dominio")

    assert not any(
        modulo.startswith(
            ("financeiro.aplicacao", "financeiro.infraestrutura")
        )
        for modulo in imports
    )


def test_aplicacao_nao_depende_de_infraestrutura():
    imports = obter_imports(PASTA_FINANCEIRO / "aplicacao")

    assert not any(
        modulo.startswith("financeiro.infraestrutura")
        for modulo in imports
    )
