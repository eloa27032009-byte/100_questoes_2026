def q_1():
    import random
    numero = 0
    soma = 0
    divisiveis_por_3 = 0
    while numero < 7:
        valor = random.randint(1,10)
        if valor % 3 == 0:
            divisiveis_por_3 = divisiveis_por_3 + 1
        numero = numero + 1
        soma = soma + valor
    print('soma')