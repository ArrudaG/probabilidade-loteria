import re

from collections import Counter
from datetime import datetime
from src.config.settings import loteria

def calcular_estatisticas(megasena):
    lista = re.split(r",\s*|\n", megasena)
    lista = [n for n in lista if n.strip()]
    return lista

def escolher_data(datas, qnt_anos, dezenas):
    ano_atual = datetime.now().year
    limite = ano_atual - qnt_anos

    novas_dezenas = []
    if loteria == "megasena" or loteria == "maismilionaria" or loteria == "quina":
        for i, data in enumerate(datas):
            ano = datetime.strptime(data, "%d/%m/%Y").year

            if ano >= limite:
                inicio = i * 6
                fim = inicio + 6
                bloco = dezenas[inicio:fim]
                novas_dezenas.extend(bloco)

    if loteria == "lotofacil":
        for i, data in enumerate(datas):
            ano = datetime.strptime(data, "%d/%m/%Y").year

            if ano >= limite:
                inicio = i * 15
                fim = inicio + 15
                bloco = dezenas[inicio:fim]
                novas_dezenas.extend(bloco)

    if loteria == "lotomania":
        for i, data in enumerate(datas):
            ano = datetime.strptime(data, "%d/%m/%Y").year

            if ano >= limite:
                inicio = i * 20
                fim = inicio + 20
                bloco = dezenas[inicio:fim]
                novas_dezenas.extend(bloco)

    return Counter(novas_dezenas)