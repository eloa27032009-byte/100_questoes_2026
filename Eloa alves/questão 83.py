def q_1():
    import random
    lista = []
    for i in range(20):
        
        numero = random.randint(0,99)
        
        lista.append(numero)
        
    print(lista)
    
    lista.sort()
    
    print('valores em ordem crescente:')
    
    print(lista)