def q_1():
    numero = []
    for i in range(11):
        valor = int(input('digite o  {i+1} numero:'))
        numero.append(valor)
    
    print('Números pares digitados:')
    
    for i in range(10):
        
        if numero[i] % 2 == 0:
            
            print(f'Número {numero[i]} na posição {i}')