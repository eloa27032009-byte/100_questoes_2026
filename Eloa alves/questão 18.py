def q_1():
    dn = int(input('digite a data de nascimento:'))
    at = 2026
    idade = at - dn
    print(f'idade: {idade}')
    
    if idade >= 16:
        print('pode votar')
    else:
        print('não pode votar')
