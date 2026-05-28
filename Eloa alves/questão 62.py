def q_1():
    pessoas_21oumais = 0
    soma = 0
    total = 0
    while True:
        idade = int(input('digite a idade:'))
        soma = soma + 1
        total = total + 1
        
        if idade >= 21:
            pessoas_21oumais += 1
            continuar = input('deseja continuar {sim/não}')
        if continuar == 'não':
             break
        media = soma / total
    print(f'quantidade de idades digitadas: {total}')
    print(f'media das idades: {soma}')
    print(f'pessoas com mais de 21 anos: {pessoas_21oumais}')