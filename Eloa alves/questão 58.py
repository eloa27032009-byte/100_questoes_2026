def q_1():
    soma = 0
    quantidade = 0
    contador = 0
    while True:
        idade = int(input('didite a idade do aluno (999 para encerrar):'))
        if idade == 999:
            break
        contador += 1
        soma = soma + idade
    if contador > 0:
        media = soma / contador
    else:
        media = 0
    print(f'Quantidade de alunos: {contador}')
    print(f'Média de idade: {media:}')