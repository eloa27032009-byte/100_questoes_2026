def q_1():
    pares = 0
    soma = 0
    total = 0
    menor = 0
    while True:
        numero = int(input('digite o numero:'))
        soma = soma + numero
        total = total + 1
        
        if total == 1:
            menor = numero
        if numero < menor:
            menor = numero
        if numero % 2 == 0:
            pares = pares + 1
            continuar = input('deseja continuar {sim/não} ')
        if continuar == 'não':
             break
        media = soma / total
    print(f'Soma entre todos os valores : {soma}')
    print(f'O menor valor digitado é: {menor}')
    print(f'Media entre todos os valores: {media}')
    print(f'A quntidade de valores pares: {pares}')