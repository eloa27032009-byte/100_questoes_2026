def q_1():
    maior_idade = 0
    menor_idade = 0
    quantidade_homem = 0
    idade_homem = 0
    while True:
        idade = int(input('digite sua idade:'))
        sexo = input('digite o seu sexo {M/F}:')
        validador = input('voce quer continuar? {sim/não}:')
        if sexo == 'M' or sexo == 'm':
            idade_homem += idade
            quantidade_homem += 1
        if sexo == 'F' or sexo == 'f':
            if menor_idade == 0 or menor_idade < idade:
                menor_idade = idade
        if maior_idade == 0 or menor_idade < idade:
            maior_idade = idade
        if validador == 'não' or validador == 'não':
            break
    media = idade_homem / quantidade_homem
    print(f'A maior idade lida é: {maior_idade}')
    print(f'Foram cadastrados {quantidade_homem} homem')
    print(f'A idade da mulher mais jovem é: {menor_idade}')
    print(f'A media de idade entre os homem é {media}')