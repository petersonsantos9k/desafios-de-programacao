numbers = [0,1, 2, 3, 4, 5, 6, 7, 8, 9]
sublist = numbers[2:7]
print(sublist)


pares = numbers[::2]
print(pares)

invertida = numbers[::-2]
print(invertida)

numbers2 = numbers.copy()
numbers[2:5] = [20, 30, 40]
print(numbers)

numbers3 = numbers2.copy()
del numbers3[2:5]
print(numbers3)