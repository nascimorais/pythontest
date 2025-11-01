def imprimeCompras():
    compras = ["Miojo", "Ovo", "Leite", "pão"]
    print ("Lista de compras")
    for item in compras:
        print("Produtor: ", item)
        print("Antes da função")
        imprimeCompras()
        print("Depois da função")

    def imprimirCompras():
        compras = ['Miojo', 'arroz', 'danoninho']
        for c in compras:
            print(c)
    print("chamando funcao: ")
    imprimirCompras()
    print("Depois da funcao")