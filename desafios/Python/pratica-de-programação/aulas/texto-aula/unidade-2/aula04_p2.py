pessoa = {
    "nome": "João da Silva", 
    "idade": 35,
    "email": "joao.silva@email.com", 
    "telefone": "+55 11 99999-8888",
    "endereco": {
        "rua": "Av. Paulista", 
        "numero": 1234,
        "cidade": "São Paulo",
        "estado": "SP",
        "cep": "01311-200"
    },
    "documentos":{
        "cpf": "123.456.789-00",
        "rg": "12.345.678-9"
    }
}

print(pessoa["nome"])
print(pessoa["endereco"]["cidade"])
print(pessoa["documentos"]["cpf"])


pessoa["idade"] = 36
pessoa["username"] = "joaosilva"



del pessoa["telefone"]
username = pessoa.pop("username")

for chave, valor in pessoa.items():
    print(f"{chave}: {valor}")

print(pessoa.keys())
print(pessoa.values())
print(pessoa.items())

if "email" in pessoa:
    print("E-mail cadastrado:", pessoa["email"])

    