def q_1():
    soma = 0
    numero = 500
    passo = 50
    print('calculo')
    while numero >= 0:
        soma += numero
        numero -= passo
    print(f'O resultado e: {soma}')