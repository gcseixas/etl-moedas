from src.extract import chamar_api
from src.load import salvar_json, processa_db
from pprint import pprint
from src.transform import transform_value


def main() -> int:
    """Executa o fluxo principal da aplicacao."""
    try:
        print("Iniciando ETL de moedas...")

        dados = chamar_api(
            'https://economia.awesomeapi.com.br/json/all'
        )
        
        salvar_json(
            dados
        )
        
        valores = transform_value(dados)
        
        processa_db(valores)
        
        
        
        
        
        
        
        
        

        print("Processo finalizado com sucesso.")
        return 0
    except Exception as exc:
        print(f"Erro ao executar o processo: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
