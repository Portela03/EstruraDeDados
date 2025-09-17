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

def ordenacao_mesclagem_iterativa(lista):
    if len(lista) <= 1:
        return lista
    
    tamanho = 1
    n = len(lista)
    
    while tamanho < n:
        for esquerda in range(0, n - tamanho, tamanho * 2):
            meio = esquerda + tamanho
            direita = min(esquerda + tamanho * 2, n)
            
            mesclado = mesclar(lista[esquerda:meio], lista[meio:direita])
            lista[esquerda:direita] = mesclado
            
        tamanho *= 2
    
    return lista

if __name__ == "__main__":
    numeros = [64, 34, 25, 12, 22, 11, 90]
    print("Lista original:", numeros)
    numeros_ordenados = ordenacao_mesclagem_iterativa(numeros.copy())
    print("Lista ordenada:", numeros_ordenados)
