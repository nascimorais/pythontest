quantidades = []
valores = []
totais = []
for i in range(5):
  qtd = int(input("Quantiidade: "))
  valor = float(input("Valor: "))
  quantidades.appnd(qtd)
  valores.append(valor )
  totais.append( (qtd * valor))
  totalGeral += (qtd * valor)
  #econtrar produto de melhor valor
maior = valores[0]
posicaoMaior = 0
for i in range(len(quantdades)):
  if valores[i]> maior:
    maior = valores[i]
    posicaoMaior = i
print(quantidades)
print(valores)
print(totais)
print("Total Estoque:", totalGeral)
print(posicaoMaior)