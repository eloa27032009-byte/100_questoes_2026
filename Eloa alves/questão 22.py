def q_1():
    ano_nascimento = int(input('digite seu ano de nascimento:'))
    ano_atual  = 2026
    idade = ano_atual - ano_nascimento
    if idade < 18:
        falta =  18 - idade
        print('falta  anos para o alistamento')
    else:
        passou = idade > 18
        print('já se passou  anos do alistamento')