def ordenacao_mesclagem(lista):
    if len(lista) <= 1:
        return lista

    meio = len(lista) // 2
    esquerda = ordenacao_mesclagem(lista[:meio])
    direita = ordenacao_mesclagem(lista[meio:])
    
    return mesclar(esquerda, direita)

def mesclar(esquerda, direita):
    resultado = []
    i = j = 0
    
    while i < len(esquerda) and j < len(direita):
        if esquerda[i] <= direita[j]:
            resultado.append(esquerda[i])
            i += 1
        else:
            resultado.append(direita[j])
            j += 1
    
    resultado.extend(esquerda[i:])
    resultado.extend(direita[j:])
    return resultado

if __name__ == "__main__":
    numeros = [38, 27, 43, 3, 9, 82, 10]
    print("Lista original:", numeros)
    numeros_ordenados = ordenacao_mesclagem(numeros)
    print("Lista ordenada:", numeros_ordenados)
