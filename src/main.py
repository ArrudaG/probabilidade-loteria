from src.services.loteria_service import buscar_loterias
from src.services.resultado_service import salvar_resultado

def main():
    loteria = buscar_loterias()
    salvar_resultado(loteria)

if __name__ == "__main__":
    main()