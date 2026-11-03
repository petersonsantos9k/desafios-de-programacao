import json


dados = {
    "nome": "Peterson",
    "idade": 18,
    "cidade": "São Paulo",
}

with open("dados.json", "w") as arquivo:
    json.dump(dados, arquivo, indent=4)

print("Arquivo JSON criado com sucesso.")

with open("dados.json", "r") as arquivo:
    dados_carregados = json.load(arquivo)

print("Dados carregados:", dados_carregados)
