def q_1():
    numero = int(input('digite o numero:'))
    for inicio in range(11):
        valor = numero * inicio
        print(f'{numero} x {inicio} = {valor}')