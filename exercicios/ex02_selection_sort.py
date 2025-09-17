def ordenacao_selecao_strings(lista):
    n = len(lista)
    for i in range(n):
        indice_minimo = i
        for j in range(i + 1, n):
            if lista[j].lower() < lista[indice_minimo].lower():
                indice_minimo = j
        lista[i], lista[indice_minimo] = lista[indice_minimo], lista[i]
    return lista

if __name__ == "__main__":
    palavras = ["banana", "Maca", "cereja", "Damasco", "elderberry"]
    print("Lista original:", palavras)
    palavras_ordenadas = ordenacao_selecao_strings(palavras)
    print("Lista ordenada:", palavras_ordenadas)
