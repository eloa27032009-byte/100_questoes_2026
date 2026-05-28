def q_1():
    nota1 = float(input('digite a nota1:'))
    nota2 = float(input('digite a nota2:'))
    media = (nota1 + nota2) / 2
    if media < 5.0:
        print('reprovado')
    if 5.0 <= media <= 6.9:
        print('recuperação')
    else: 
        print('aprovado')