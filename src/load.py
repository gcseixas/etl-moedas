import json
from datetime import datetime
from config.config import PASTA_JSON
from config.data import get_db
from psycopg2.extras import execute_values

data_atual = datetime.now().strftime("%Y-%m-%d_%H-%M")

def salvar_json(dados):
    
    caminho = PASTA_JSON / f"dados-brutos-{data_atual}.json"

    with caminho.open("w", encoding="utf-8") as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)
        
        
        
def processa_db(valores):
    
    with get_db() as cur:
        #TODO Ajustar query
        # staging
        execute_values(
            cur,
            "INSERT INTO stg_cotacao (code, codein, name, high, low, varbid, pctchange, bid, ask, timestamp, create_date) VALUES %s",
            valores
        )    


#TODO Implementar salvamento CSV
    # Dados brutos

