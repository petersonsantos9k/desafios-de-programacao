produto = {
    "codigo": None,
    "nome": None,
    "preco": None,
    "quantidade": None
}

produtos = []
def cadastrar_produto():

    if len(produtos) == 0:
        print("Cadastre o primeiro produto:")
    else:
        print("Cadastre um novo produto.")

    codigo = int(input("Digite o código do produto: "))

    if codigo <= 0:
        print("Código inválido. O código deve ser um número positivo.")
        return
    
    for produto in produtos:
        if produto["codigo"] == codigo:
            print("Produto já cadastrado com esse código.")
            return

    nome = str(input("Digite o nome do produto: "))
    preco = float(input("Digite o preço do produto: "))
    if preco < 0:
        print("Preço inválido. O preço não pode ser negativo.")
        return
    quantidade = int(input("Digite a quantidade do produto: "))
    if quantidade < 0:
        print("Quantidade inválida. A quantidade não pode ser negativa.")
        return

    produto = {
        "codigo": codigo,
        "nome": nome,
        "preco": preco,
        "quantidade": quantidade
    }

    produtos.append(produto)


def calcular_qtd_produtos():
    total = 0
    for produto in produtos:
        total += produto["quantidade"]
    print(f"Quantidade de produtos armazenados: {total}")


while True:
    print("\nSistema de Controle de Estoque")
    print("1. Cadastrar produto")
    print("2. Calcular quantidade de produtos")
    print("3. Listar produtos cadastrados")
    print("4. Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar_produto()
    elif opcao == "2":
        calcular_qtd_produtos()
    elif len(produtos) > 0 and opcao == "3":
        print("Produtos cadastrados:")
        for produto in produtos:
            print(f"- {produto['nome']} (Código: {produto['codigo']}) - Preço: R$ {produto['preco']:.2f} - Quantidade: {produto['quantidade']}")
    elif opcao == "4":
        print("Saindo do sistema...")
        break
    else:
        print("Opção inválida. Tente novamente.")




