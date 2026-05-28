def q_1():
    def par_ou_impar(numero):
        if numero % 2 == 0:
            print('o numero e par.')
        else:
            print('o numero e impar.')
    valor = int(input('digite um numero inteiro:'))
    par_ou_impar(valor)