import requests
import logging

from src.config.settings import url

def buscar_loterias():
    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        dados = response.json()

        resultados = []

        for concurso in dados:
            dezenas = concurso.get("dezenas")

            if dezenas:
                dezenas_formatadas = ", ".join(dezenas)
                resultados.append(f"{dezenas_formatadas}")

        return "\n".join(resultados)

    except Exception as e:
        logging.error(f"Erro ao buscar loterias: {e}")
        return None