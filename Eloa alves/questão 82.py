def q_1():
    notas = []
    soma = 0
    for x in range(10):
        nota = float(input('digite a nota:'))
        notas.append(nota)
        soma += nota
    media = soma / 10
    print('media de turma: {media}')
    print('alunos acima de media')
    
    for x in range(10):
        if notas [x] > media:
            print(x)
    maior = max(notas)
    print('maior nota: {maior}')
    print('posiçoes de maoir nota:')
    
    for x in range(10):
        if notas[x] == maior:
            print(x)