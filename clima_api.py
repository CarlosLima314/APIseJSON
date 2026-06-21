"""
Grupo 06 - Introdução a APIs e JSON
Tema: O que é API, O que é JSON, Como consumir uma API simples com Python

Este script consulta a API pública Open-Meteo (gratuita, sem necessidade
de chave/cadastro) e mostra a temperatura atual de uma cidade.
"""

import requests  # biblioteca usada para fazer requisições HTTP em Python

# 1. Definimos a URL da API e os parâmetros que queremos enviar.
# Aqui usamos as coordenadas de Coqueiral/MG como exemplo.
url = "https://api.open-meteo.com/v1/forecast"
parametros = {
    "latitude": -21.43,
    "longitude": -45.26,
    "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
    "timezone": "America/Sao_Paulo"
}

# 2. Fazemos a requisição GET: estamos "pedindo" dados ao servidor da API.
resposta = requests.get(url, params=parametros)

# 3. Verificamos se a requisição deu certo (código 200 = sucesso).
if resposta.status_code == 200:
    # 4. A API devolve os dados em formato JSON (texto estruturado em
    # chave:valor, parecido com um dicionário Python).
    # O método .json() converte esse texto em um dicionário Python.
    dados = resposta.json()

    print("JSON recebido da API:")
    print(dados)
    print()

    # 5. Agora acessamos só as informações que queremos dentro do JSON.
    clima_atual = dados["current"]
    temperatura = clima_atual["temperature_2m"]
    umidade = clima_atual["relative_humidity_2m"]
    vento = clima_atual["wind_speed_10m"]

    print("----- Clima atual -----")
    print(f"Temperatura: {temperatura} °C")
    print(f"Umidade do ar: {umidade}%")
    print(f"Velocidade do vento: {vento} km/h")

else:
    print(f"Erro ao acessar a API. Código retornado: {resposta.status_code}")
