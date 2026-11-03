matriz = [
[1, 2, 3],
[4, 5, 6],
[7, 8, 9]
]
print(matriz[1][2])

for elemento in matriz:
    for item in elemento:
        print(item, end=" ")
    print()