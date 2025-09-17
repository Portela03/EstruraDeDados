def ordenacao_insercao_segundo_elemento(listas):
    listas_indexadas = list(enumerate(listas))
    
    for i in range(1, len(listas_indexadas)):
        chave = listas_indexadas[i]
        j = i - 1
        while j >= 0 and listas_indexadas[j][1][1] > chave[1][1]:
            listas_indexadas[j + 1] = listas_indexadas[j]
            j -= 1
        listas_indexadas[j + 1] = chave
    
    return [item[1] for item in listas_indexadas]

if __name__ == "__main__":
    listas = [
        [1, 5, 3],
        [4, 2, 6],
        [7, 9, 8]
    ]
    print("Listas originais:", listas)
    listas_ordenadas = ordenacao_insercao_segundo_elemento(listas)
    print("Ordenado pelo segundo elemento:", listas_ordenadas)
