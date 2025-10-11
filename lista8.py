a = [1, 3, 5]
print(a)
b = a
print(b)
a.append(-5)
print(a)
print(b) 




#b aponta para a mesma referência de A
b = a[:]
print(b)