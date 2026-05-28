def q_1():
    import random
    validador = 0
    acima_de_cinco = 0
    divisiveis_por_3 = 0
    
    while validador <= 20:
        valor = random.randint(0,10)
        print(valor, end = " " )
        
        if valor > 5:
            acima_de_cinco = acima_de_cinco + 1
            
        if valor % 3 == 0 and valor > 0:
            divisiveis_por_3 =  divisiveis_por_3 + 1
            
    
        
        
        validador = validador  + 1
        
    print()
    print(f'quantidade acima de 5: {acima_de_cinco}')
    print(f'quantidade divisiveis por 3: {divisiveis_por_3}')
