def ordenacao_rapida_com_contagem(lista):
    comparacoes = {'total': 0}
    
    def particionar(baixo, alto):
        pivo = lista[alto]
        i = baixo - 1
        
        for j in range(baixo, alto):
            comparacoes['total'] += 1
            if lista[j] <= pivo:
                i += 1
                lista[i], lista[j] = lista[j], lista[i]
        
        lista[i + 1], lista[alto] = lista[alto], lista[i + 1]
        return i + 1
    
    def ordenacao_rapida_auxiliar(baixo, alto):
        if baixo < alto:
            pi = particionar(baixo, alto)
            ordenacao_rapida_auxiliar(baixo, pi - 1)
            ordenacao_rapida_auxiliar(pi + 1, alto)
    
    ordenacao_rapida_auxiliar(0, len(lista) - 1)
    return lista, comparacoes['total']

if __name__ == "__main__":
    numeros = [64, 34, 25, 12, 22, 11, 90]
    print("Lista original:", numeros)
    numeros_ordenados, total_comparacoes = ordenacao_rapida_com_contagem(numeros.copy())
    print("Lista ordenada:", numeros_ordenados)
    print("Número de comparações:", total_comparacoes)
