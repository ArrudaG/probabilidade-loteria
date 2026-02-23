from pathlib import Path
from src.services.cerebro_service import calcular_estatisticas

def salvar_resultado(megasena):

    pasta = Path("reports")
    pasta.mkdir(parents=True, exist_ok=True)

    arquivo = pasta / "resultado.txt"

    resultado = calcular_estatisticas(megasena)

    with open(arquivo, "w", encoding="utf-8") as f:
        for numero, qtd in resultado.most_common():
            linha = f"Número: {numero}, apareceu: {qtd} vezes\n"
            f.write(linha)