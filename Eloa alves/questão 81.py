def q_1():
    idades = []
    soma = 0
    maior = 0
    
    for posicao in range(8):
        idade = int(input('digite a idade:'))
        idades.append(idade)
        soma += idade
        
        if idade > maior:
            maior = idade
    media = soma / 8
    print('media das idades:' , media)
    print('posicoes com pessoas maiores de 25 anos:')
    for posicao in range(6):
        if idades[posicao] > 25:
            print(posicao)
    print('maior idade digitada:',media)
    print('posicoes da maior idade:')
    for posicao in range(8):
        if idades[posicao] == maior:
            print(posicao)