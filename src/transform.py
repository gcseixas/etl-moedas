import pandas as pd
from config.schema import tipos

def transform_df(dados: dict) -> pd.DataFrame:
    df = pd.DataFrame.from_dict(dados, orient="index")
    
    df.reset_index(inplace=True)
    df.rename(columns={"index": "moeda"}, inplace=True)

    return df

def converter(chave, valor):
    try:
        return tipos[chave](valor)
    except:
        return valor

def transform_value(dados):
    valores = []

    for moeda in dados.values():
        tupla = tuple(
            converter(chave, valor)
            for chave, valor in moeda.items()
        )
        valores.append(tupla)
        
    return valores
        
        
#TODO Implementar tratamento para gerar as tuplas necessárias
# dados = [
#     {"nome": "Ana", "valor": 100},
#     {"nome": "João", "valor": 200},
# ]

# valores = [(d["nome"], d["valor"]) for d in dados]