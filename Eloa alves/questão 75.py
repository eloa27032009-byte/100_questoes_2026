def q_1():
    lista = [1,1]
    
    for c in range(2,16):
        
        proximo = lista[-1] + lista[-2]
        
        lista.append(proximo)
        
    print(lista)