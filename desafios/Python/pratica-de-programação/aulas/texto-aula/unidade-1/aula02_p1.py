# Lista homogênea de números inteiros
numeros = [10, 20, 30, 40, 50]
# Acessar o terceiro elemento (índice 2)
print("Lista homogênea:", numeros)
print("Terceiro elemento:", numeros[2])

# Lista heterogênea com diferentes tipos de dados
dados = ["sol", 32, 2.4, "lua", 64, True, -1.2]
# Acessar o quarto elemento (índice 3)
print("Lista heterogênea:", dados)
print("Quarto elemento:", dados[3])

import array
# Criar um array de números inteiros (‘i’ indica tipo inteiro)
numeros = array.array('i', [10, 20, 30, 40, 50])
# Exibir o array completo
print("Array:",  numeros)
# Acessar o terceiro elemento (índice 2)
print("Terceiro  elemento:",  numeros[2])
