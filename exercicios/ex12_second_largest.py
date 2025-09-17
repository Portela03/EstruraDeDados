def encontrar_segundo_maior(lista):
    if len(lista) < 2:
        return None
    
    maior = segundo_maior = float('-inf')
    
    for num in lista:
        if num > maior:
            segundo_maior = maior
            maior = num
        elif num > segundo_maior and num != maior:
            segundo_maior = num
    
    return segundo_maior if segundo_maior != float('-inf') else None

if __name__ == "__main__":
    numeros = [12, 35, 1, 10, 34, 1, 35]
    print("Lista:", numeros)
    segundo = encontrar_segundo_maior(numeros)
    if segundo is not None:
        print("Segundo maior elemento:", segundo)
    else:
        print("Não foi encontrado segundo maior elemento")
