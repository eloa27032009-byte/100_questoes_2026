def q_1():
    n1 = int(input('digite o primeiro número:'))
    n2 = int(input('digite o segundo número:'))
    
    if  n1 > n2:
        print(f'o primeiro valor é o maior')
    if  n2 > n1:
        print(f'o segundo valor é o maior')
    if  n1 == n2:
        print(f'não existe valor maior, os dois são iguais')