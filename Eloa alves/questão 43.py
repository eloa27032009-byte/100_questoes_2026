def q_1():
    inicio = 30
    while inicio > 1:
        if inicio % 4 == 0:
            print({inicio}, end=" ")
        else:
            print(inicio, end=" ")
        inicio = inicio - 1
    print('Acabou!')
