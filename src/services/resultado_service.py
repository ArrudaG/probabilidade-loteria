from pathlib import Path

def salvar_resultado(resultado):

    pasta = Path("reports")
    pasta.mkdir(parents=True, exist_ok=True)

    arquivo = pasta / "resultado.txt"

    with open(arquivo, "w", encoding="utf-8") as f:
        for numero, qtd in resultado.most_common():
            linha = f"Número: {numero}, apareceu: {qtd} vezes\n"
            f.write(linha)