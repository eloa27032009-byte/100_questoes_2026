def q_1():
    n = input('digite o nome do aluno:')
    n1 = float(input('digite a nota: '))
    n2 = float(input('digite a nota:'))
    media = (n1 + n2) / 2
    if media >= 7:
        print('aprovado')
    else:
        print('reprovado')