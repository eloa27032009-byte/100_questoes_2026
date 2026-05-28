def q_1():
    import random
    lista = []
    for i in range(30):
        numero = random.randint(1,15)
        lista.append(numero)
    print(lista)
    chave = int(input('digite um numero de 1 a 15: '))
    contador = 0
    print('a chave foi encontrada nas posições:')
    for i in range(30):
        if lista[i] == chave:
            contador += 1
    print(f'o numero {chave} apareceu {contador} : ')