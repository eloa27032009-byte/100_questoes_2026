def q_1():
    def contador(inicio, fim, incremento):
        if incremento == 0:
            print('o incremento não pode ser zero')
            return
        if inicio < fim:
            while inicio <= fim:
                print(inicio, end=' ')
                inicio += incremento
        else:
            while inicio <= fim:
                print(inicio, end=' ')
                inicio += incremento
        print()
    inicio = int(input('digite o valor inicio:'))
    fim = int(input('digite o valor final:'))
    incremento = int(input('digite incremento:'))
    contador(inicio, fim, incremento)