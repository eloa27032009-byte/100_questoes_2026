def q_1():
    def fibonacci(qtd):
        a = 1
        b = 1
        for i in range(qtd):
            print(a, end='>>')
            prox = a + b
            a = b
            b = prox
        print('fim')
    termos = int(input("Quantos termos da sequência Fibonacci deseja mostrar? "))
    fibonacci(termos)