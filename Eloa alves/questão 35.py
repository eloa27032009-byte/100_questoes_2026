def q_1():
    tipo = input('Digite o tipo do carro (popupar/luxo):')
    dias = float(input('quantos dias o carro foi alugado?:'))
    Km = float(input('quantos km o carro percorreu?:'))
    if tipo == 'popular':
        alugel = dias * 90
    if Km <= 100:
        valor = Km * 0.20
    else:
        valor = Km * 0.10
    if tipo == 'luxo':
        alugel = dias * 150
    if Km <= 200:
        valor = Km * 0.30
    else:
        alugel = Km * 0.25
    total = alugel + valor
    print(f'valor do alugel:{alugel}')
    print(f'valor dos km rodados: {valor}')
    print(f'valor total a pagar: {total}')