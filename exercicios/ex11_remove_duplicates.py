def remover_duplicados(lista):
    vistos = set()
    resultado = []
    for item in lista:
        if item not in vistos:
            vistos.add(item)
            resultado.append(item)
    return resultado

if __name__ == "__main__":
    numeros = [1, 3, 5, 3, 7, 1, 9, 3, 5]
    print("Lista original:", numeros)
    numeros_unicos = remover_duplicados(numeros)
    print("Lista sem duplicados:", numeros_unicos)
