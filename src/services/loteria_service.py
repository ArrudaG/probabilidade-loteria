import requests
import logging

from src.config.settings import url

def buscar_dezenas():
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

    except Exception as erro:
        logging.error(f"Erro ao buscar dezenas: {erro}")
        return None

def buscar_datas():
    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        dados = response.json()

        resultados = []

        for concurso in dados:
            data = concurso.get("data")

            if data:
                resultados.append(data.strip())

        return resultados

    except Exception as erro:
        logging.error(f"Erro ao buscar datas: {erro}")
        return None