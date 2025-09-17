def ordenacao_insercao_decimais(lista):
    for i in range(1, len(lista)):
        chave = lista[i]
        j = i - 1
        while j >= 0 and lista[j] > chave:
            lista[j + 1] = lista[j]
            j -= 1
        lista[j + 1] = chave
    return lista

if __name__ == "__main__":
    decimais = [3.14, 1.41, 2.71, 0.58, 1.73, 2.23]
    print("Lista original:", decimais)
    decimais_ordenados = ordenacao_insercao_decimais(decimais)
    print("Lista ordenada:", decimais_ordenados)
