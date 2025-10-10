N = int(input("Digite o valor de  N:"))
media = 0
total = 0
while total < N:
    x = int(input("Digite o valor de x:"))
    media = media + x
    total = total + 1
media = media / N
print("media = ", media)

for n in [10, 30, 55, 11, - 1, 15]
    print(n)

lista = [10, 30, 55, 11, -1, 15]
for n in lista:
    print(n)
    soma += n
print("soma da lista:", soma)

produtos = ["maça", "celular", "lolznho", "onbus"]
for p in produtos:
    print(p) 
for n in range(5,10):
    print(n)

    
    //





    nota = 0
nota = input("Dê uma nota")
print(nota)
if nota >= 30 and nota < 60:
    print("aluno deverá fazer sub")





    //



n = int(input("Digite um número"))
if n % 2 == 0:
    print("par")
else:
    print("impar")

//


nome = input("Nome")
produto = int(input("produto"))
valor = float(input("valor"))
quantidade = int(input("quantidade"))
forma = int(input(" forma de pagamento, selecione e escreva: á vista ou á prazo"))
valorFInal = 0.0
total = valor * quantidade
if forma == 1:
   print("pagamento a vista")
   vista = valor
   vista = vista/100 * 10
elif forma == 2:
   parcelas = int(input(" Quantas parcelas você deseja?"))
   print("pagamento a prazo")
   if parcelas <= 5:
      acrescimo = total * 0.15
   else:
      acrescimo = total * 0,2 

      valorFnal = total + acrescimo
      valorParcela = valorFinal / parcelas
print(f"valor total: {total}")
print(f"Acrecimo: {acrescimo}")
print(f"total a pagar: {valorFinal}")