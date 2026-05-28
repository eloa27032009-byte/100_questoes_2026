def q_1():
    nome = input('digite o nome do funcionario:')
    salario = float(input('digite o salario atual:'))
    anos = int(input('anos de empresa:'))
    if anos and 3:
        aumento = salario * 0.03
    if anos > 3 and anos < 10:
        aumento = salario * 0.012
    else:
        aumento = salario * 0.20
    novo_salario = salario * salario
    print(f'o aumento foi de {aumento}')
    print(f'novo salario e {salario}')