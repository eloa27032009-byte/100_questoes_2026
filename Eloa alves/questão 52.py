def q_1():
    import random
    soma_idade = 0
    maiores_18 = 0
    menores_5 = 0
    maior_idade = 0
    validador = 0
    
    while validador < 10:
        idade = random.randint(1,99)
        if idade > 18:
            maiores_18 = maiores_18 + 1
        if idade < 5:
            menores_5 = menores_5 + 1
        if idade > maior_idade:
            maior_idade = idade
           
        soma_idade = soma_idade + idade
        validador = validador + 1
        
        
    media = soma_idade / 10
    print(f'A media e {media}')
    print(f'Quantidade de pessoas maiores que 18: {maiores_18}')
    print(f'Quantidade de pessoas menores que 5: {menores_5}')
    print(f'maior idade: {maior_idade}')  