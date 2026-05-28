def q_1():
    def somador(a,b):
        soma = a + b
        print(f'A soma e:{soma}')
    n1 = int(input('digite o primeiro numero:'))
    n2 = int(input('digite o segundo numero:'))
    
    somador(n1,n2)