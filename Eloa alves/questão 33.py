def q_1():
    valor_casa = float(input('Digite o valor da casa:'))
    salario = float(input('Digite o salario do comprador:'))
    anos = float(input('Quantos anos de financiamento?:'))
    meses = anos * 12 
    prestação = valor_casa / meses
    limite = salario * 0.30
    print(f'quantidade de meses: {meses}')
    print(f'A prestação mensal {prestação}:')
    print(f'30% do salario: {limite}:')
    if prestação <= limite:
        print(f'Empréstimo Aprovado!')
    else:
        print(f'Empréstimo Negado!')