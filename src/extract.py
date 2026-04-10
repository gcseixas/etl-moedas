import requests
import json

def chamar_api(endpoint):
    response = requests.get(endpoint)
    dados = response.json()
    
    return dados

