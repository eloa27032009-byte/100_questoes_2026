def q_1():
    valo1 = int(input('Digite o primeiro valor:'))
    valor2 = int(input('Digite o ultimo valor:'))
    valor3= int(input('Digite  incremento:'))
    numero = valor1
    while numero <= valor2:
        print(numero, end=" ")
        numero += valor3
    print('Acabou!')