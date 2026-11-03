def adicionar_elemento(lista):
    lista.append(100)	# Modifica a lista original
 
numeros = [10, 20, 30]
adicionar_elemento(numeros)
print("Lista após a função:", numeros)


def addicionar_elemento_copia(lista):
    nova_lista = lista.copy()  
    nova_lista.append(200)    
    return nova_lista


nova_lista = addicionar_elemento_copia(numeros)
print("Lista original:", numeros)
print("Nova lista:", nova_lista)