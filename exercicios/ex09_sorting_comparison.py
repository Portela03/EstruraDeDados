import time
import random

def ordenacao_bolha(lista):
    n = len(lista)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    return lista

def ordenacao_rapida(lista):
    if len(lista) <= 1:
        return lista
    pivo = lista[len(lista) // 2]
    esquerda = [x for x in lista if x < pivo]
    meio = [x for x in lista if x == pivo]
    direita = [x for x in lista if x > pivo]
    return ordenacao_rapida(esquerda) + meio + ordenacao_rapida(direita)

def comparar_algoritmos_ordenacao():
    lista_teste = [random.randint(1, 10000) for _ in range(1000)]
    
    lista_bolha = lista_teste.copy()
    inicio = time.time()
    ordenacao_bolha(lista_bolha)
    tempo_bolha = time.time() - inicio
    
    lista_rapida = lista_teste.copy()
    inicio = time.time()
    ordenacao_rapida(lista_rapida)
    tempo_rapido = time.time() - inicio
    
    return tempo_bolha, tempo_rapido

if __name__ == "__main__":
    tempo_bolha, tempo_rapido = comparar_algoritmos_ordenacao()
    print(f"Tempo Ordenação Bolha: {tempo_bolha:.4f} segundos")
    print(f"Tempo Ordenação Rápida: {tempo_rapido:.4f} segundos")
    print(f"Ordenação Rápida é {tempo_bolha/tempo_rapido:.2f}x mais rápida que Ordenação Bolha")
