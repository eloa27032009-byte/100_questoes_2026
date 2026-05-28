def q_1():
    homem = 0
    mulher = 0
    total_salario = 0
    sexo = 0
    while True:
        salario = float(input('digite o salario do funcionario:'))
        sexo = input('digite o sexo (m/f):')
        if sexo == 'm':
            homem += salario
        if sexo == 'f':
            mulher += salario
        else:
            print('sexo invalido! Não sera contabilizado.')
        continuar = input('deseja continuar (s/n):')
        if continuar != 's':
            break
        print(f'Total de salários pagos aos homens: R$ {homem:}')
        print(f'Total de salários pagos às mulheres: R$ {mulheres:}')
