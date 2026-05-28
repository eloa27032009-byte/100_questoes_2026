def q_1():
    nome = input('digite o nome do cliente:')
    sexo = input('digite o sexo:')
    valor_compra = float(input('valor da compra:R$ '))
    if sexo == 'feminino':
        desconto = 13
        valor_final = valor_compra * (1 - 13 / 100)
