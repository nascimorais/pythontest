a = [9, 8, 7]
print(a)

b = a 
print(b)

b.append(333)
print(b)
print(a)

del a[1]
print(a)
print(b)

print(id(a))
print(id(b))
if 7 in b:
    print("7 na lista")
print(b)
b.append(55)
print(b)
b.insert(00, 99)
print(b)