import re

from collections import Counter

def calcular_estatisticas(megasena):
    lista = re.split(r",\s*|\n", megasena)
    lista = [n for n in lista if n.strip()]
    return Counter(lista)