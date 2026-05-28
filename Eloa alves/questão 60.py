def q_1():
    qtd_pessoas = 6
    soma_idade = 0
    maior_idade = 0
    nome_mais_velho = 0
    nome_mulher_jovem = 0
    menor_idade_mulher = 0
    homens_mais_30 = 0
    mulheres_menos_18 = 0
    media_idade = 0
    while True:
        nome = input('digite o nome:')
        idade = int(input('digite a idade:'))
        sexo = input('digite o sexo {m/f}')
        if idade > maior_idade:
            maior_idade = idade
            nome_mais_velho = nome
        if sexo == "F" and idade < menor_idade_mulher:
            menor_idade_mulher = idade
            nome_mulher_jovem = nome
        if sexo == "M" and idade > 30:
            homens_mais_30 += 1
        if  sexo == "F" and idade < 18:
            mulheres_menos_18 += 1
        continuar = input('deseja continuar? {sim/não}: ')
        if continuar == 'não':
            break
    media_idade = soma_idade / qtd_pessoas
    
    print(f'Pessoa mais velha: {nome_mais_velho}')
    print(f'Mulher mais jovem: {nome_mulher_jovem}')
    print(f'Média de idade do grupo: {media_idade:}')
    print(f'Homens com mais de 30 anos: {homens_mais_30}')
    print(f'Mulheres com menos de 18 anos: {mulheres_menos_18}')