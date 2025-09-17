class Pilha:
    def __init__(self):
        self.itens = []
    
    def empilhar(self, item):
        self.itens.append(item)
    
    def desempilhar(self):
        if not self.esta_vazia():
            return self.itens.pop()
        return None
    
    def esta_vazia(self):
        return len(self.itens) == 0

def decimal_para_binario(decimal):
    if decimal == 0:
        return "0"
    
    pilha = Pilha()
    num = abs(decimal)
    
    while num > 0:
        resto = num % 2
        pilha.empilhar(resto)
        num //= 2
    
    binario = ""
    while not pilha.esta_vazia():
        binario += str(pilha.desempilhar())
    
    return "-" + binario if decimal < 0 else binario

if __name__ == "__main__":
    numeros_teste = [13, 42, 7, 0, -13]
    
    for num in numeros_teste:
        binario = decimal_para_binario(num)
        print(f"Decimal: {num} -> Binário: {binario}")
