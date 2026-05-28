def q_1():
    soma = 0
    numero = ('digite o numero para soma (digite 1111 para parar):')
    while numero != 1111: 
        numero = int(input('digite o numero: '))
        soma = soma + numero
        
        
    print(f'a somatoria final {soma}:')