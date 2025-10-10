N = 5
notas = []
for i in range(1, N+1):
    x = int(input("Nota do aluno:"))
    notas.append(x)

media = 0
for n1 in notas:
    media = media + n1
meda = media / N

for n1 in notas:
    if n1 > media:
        print("Aprovado: ", n1)