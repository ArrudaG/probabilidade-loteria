from src.config.settings import qtd_anos
from src.services.loteria_service import buscar_dezenas, buscar_datas
from src.services.cerebro_service import calcular_estatisticas, escolher_data
from src.services.resultado_service import salvar_resultado

def main():
    dezenas = calcular_estatisticas(buscar_dezenas())
    resultado = escolher_data(buscar_datas(), qtd_anos, dezenas)
    salvar_resultado(resultado)

if __name__ == "__main__":
    main()