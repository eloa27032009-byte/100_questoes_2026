def q_1():
    numero = []
    
    for i in range(16):
        
        valor = int(input('digite o {i+1} numero:'))
        
        numero.append(valor)
        
    print('vetor completo:')
    
    print(numero)
    
    for i in range(15):
        
        if numero[i] % 10 == 0:
            
            print(f'posição {i}: {numero[i]}')