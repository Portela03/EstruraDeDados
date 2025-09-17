def inverter_lista(lista):
    return lista[::-1]

def inverter_lista_manual(lista):
    esquerda = 0
    direita = len(lista) - 1
    
    while esquerda < direita:
        lista[esquerda], lista[direita] = lista[direita], lista[esquerda]
        esquerda += 1
        direita -= 1
    
    return lista

if __name__ == "__main__":
    numeros = [1, 2, 3, 4, 5]
    print("Lista original:", numeros)
    
    numeros_invertidos1 = inverter_lista(numeros.copy())
    print("Lista invertida (usando slice):", numeros_invertidos1)
    
    numeros_invertidos2 = inverter_lista_manual(numeros.copy())
    print("Lista invertida (usando troca manual):", numeros_invertidos2)
