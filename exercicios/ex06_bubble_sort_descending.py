def ordenacao_bolha_decrescente(lista):
    n = len(lista)
    trocas = 0
    
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista[j] < lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                trocas += 1
    
    return lista, trocas

if __name__ == "__main__":
    numeros = [64, 34, 25, 12, 22, 11, 90]
    print("Lista original:", numeros)
    numeros_ordenados, quantidade_trocas = ordenacao_bolha_decrescente(numeros.copy())
    print("Lista ordenada (decrescente):", numeros_ordenados)
    print("Número de trocas:", quantidade_trocas)
