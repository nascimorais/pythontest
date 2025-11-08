def calcularMedia(numero):
    #soma = 0
    #for n in numeros:
       # soma = (n for n in numeros)
       # cont = cont + 1
        return sum(numeros) / len(numeros)
def mediaPOnderada(numeros, pesos):
        soma = 0
        for n in range(len(numeros)):
                soma += numeros[n * pesos[n]]
              
        return soma / sum(pesos)
                
lista = [2, 4, 5, 7, 8]
pesos = [1, 1, 2, 3, 1]

print("Tamanho: ", len(lista))
calcularMedia(lista)
print("media: ", media)