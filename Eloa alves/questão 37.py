def q_1():
    salario = float(input('Digite o seu salario atual:'))
    genero = input('Digite o seu genero (m/f):')
    anos = float(input('Digite quantos anos de empresa voce tem:'))
    if genero == 'f':
        if anos < 15:
            aumento = salario * 0.05
    elif anos <= 20:
        aumento = salario * 0.12
    else:
        aumento = salario * 0.23
    if genero == 'm':
        if anos < 30:
            aumento = salario * 0.03
    elif anos <= 30:
        aumento = salario * 0.13
    else:
        aumento = salario * 0.25
    novo_salario = salario = (salario + aumento)
    print(f'O seu novo salario e: {novo_salario}')