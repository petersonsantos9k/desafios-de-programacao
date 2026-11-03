numeros = [10,20,30]
numeros.append(40)

numeros.insert(1, 15)

numeros.extend([50, 60])
numeros.remove(30)

del numeros[0]

print(numeros)  

numeros.clear()
numeros.append(10)
numeros[0] = 100

print(numeros)

if 100 in numeros:
    print("O número 100 está na lista.")

for i in range(len(numeros)):

    if numeros[i] == 100:
        print("O número 100 está na posição", i)

    break

