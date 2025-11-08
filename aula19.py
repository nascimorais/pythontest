
def calcular(a, b, operacao):
    if operacao.lower() == "somar":
        return a + b
    elif operacao == "subtrair":
        return a - b
    elif operacao == "multiplicar":
        return a * b
    elif operacao == "dividir":
        return a / b
 
o = input("Digite a operacao:").strip() #remove espaço antes e dps
valor1 = int(input("Valor 1:"))
valor2 = int(input("Valor 2:"))
    
print("Resultado", calcular(valor1, valor2, o))