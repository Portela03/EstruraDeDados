def ordenacao_selecao_min_max(lista):
    n = len(lista)
    esquerda = 0
    direita = n - 1
    
    while esquerda < direita:
        indice_minimo = esquerda
        indice_maximo = esquerda
        
        for i in range(esquerda + 1, direita + 1):
            if lista[i] < lista[indice_minimo]:
                indice_minimo = i
            if lista[i] > lista[indice_maximo]:
                indice_maximo = i
        
        if indice_minimo != esquerda:
            lista[esquerda], lista[indice_minimo] = lista[indice_minimo], lista[esquerda]
            if indice_maximo == esquerda:
                indice_maximo = indice_minimo
        
        if indice_maximo != direita:
            lista[direita], lista[indice_maximo] = lista[indice_maximo], lista[direita]
        
        esquerda += 1
        direita -= 1
    
    return lista

if __name__ == "__main__":
    numeros = [64, 34, 25, 12, 22, 11, 90]
    print("Lista original:", numeros)
    numeros_ordenados = ordenacao_selecao_min_max(numeros.copy())
    print("Lista ordenada:", numeros_ordenados)
