def exibir_dados(dados):
    nome, idade, cidade = dados
    print(f"Nome: {nome}, Idade: {idade}, Cidade: {cidade}")

pessoa = ("João da Silva", 35, "São Paulo")
exibir_dados(pessoa)


def calcular_idade_futura(idade_atual, anos):
    idade_futura = idade_atual + anos
    return idade_atual, idade_futura

idade_atual, idade_futura = calcular_idade_futura(35, 5)
print(f"Idade atual: {idade_atual}, Idade em 5 anos: {idade_futura}")

def exibir_dados_pessoais(dados):
    print(f"Nome: {dados['nome']}, Idade: {dados['idade']}, Cidade: {dados['cidade']}")

pessoa2 = {
    "nome": "Maria Souza",
    "idade": 28,
    "cidade": "Rio de Janeiro"
}

exibir_dados_pessoais(pessoa2)

def adicionar_email(pessoa):

    nova_pessoa = pessoa.copy()

    nova_pessoa["email"] = "joao.silva@example.com"

    return nova_pessoa

dados_pessoais = {
    "nome": "João da Silva",
    "idade": 35,
    "cidade": "São Paulo"
}

dados_modificados = adicionar_email(dados_pessoais)
print(dados_pessoais)
print(dados_modificados)