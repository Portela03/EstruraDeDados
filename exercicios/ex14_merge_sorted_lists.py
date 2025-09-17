def mesclar_listas_ordenadas(lista1, lista2):
    resultado = []
    i = j = 0
    
    while i < len(lista1) and j < len(lista2):
        if lista1[i] <= lista2[j]:
            resultado.append(lista1[i])
            i += 1
        else:
            resultado.append(lista2[j])
            j += 1
    
    resultado.extend(lista1[i:])
    resultado.extend(lista2[j:])
    
    return resultado

if __name__ == "__main__":
    lista1 = [1, 3, 5, 7]
    lista2 = [2, 4, 6, 8]
    print("Primeira lista ordenada:", lista1)
    print("Segunda lista ordenada:", lista2)
    mesclada = mesclar_listas_ordenadas(lista1, lista2)
    print("Lista mesclada ordenada:", mesclada)
