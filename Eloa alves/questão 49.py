def q_1():
    import random
    pares = 0
    impares = 0
    numero = int(input('Digite o numero:'))
    while numero <= 6:
        valor = random.randint(1,7)
        if valor % 2 == 0:
            pares = pares + 1
        else:
            impares = impares + 1
            
    print('pares')
    print('impares')
