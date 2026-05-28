def q_1():
    ano = int(input('digite o ano:'))
    calculo = ano % 4
    if calculo == 0:
        print('ano bissexto')
    else:
        print('não bissexto')