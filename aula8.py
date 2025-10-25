matriz = [[1, 2, 3],[4, 5, 6], [7, 8, 9]]
print(matriz)
print(matriz[1][1])
del matriz[2][0]
print(matriz)
print("#### matriz impressao ###")
soma = 0
for linha in matriz:
    for coluna in linha:
        print(coluna)
        soma += coluna
print("Soma matriz: ", soma)