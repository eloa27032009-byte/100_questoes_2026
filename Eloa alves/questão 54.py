def q_1():
    validador = 0
    soma = 0
    altas_e_pesadas = 0
    baixo_e_pesado = 0
    mais_90kg = 0
    menor_50kg = 0
    pessoas = 0 
    while validador < 7:
        peso = float(input('peso (kg):'))
        altura = float(input('altura (m):'))
        if peso > 90:
            mais_90kg = mais_90kg + 1
        if peso < 50 and altura > 100:
            baixo_e_pesado = baixo_e_pesado + 1
        if pessoas < 1.90 and peso > 100:
            altas_e_pesadas = altas_e_pesadas + 1
            
        validador = validador + 1
        media_altura = soma / 7
           
           
    print(f" Média de altura do grupo: {soma}m")
    print(f" Pessoas com mais de 90Kg: {mais_90kg}")
    print(f" Pessoas < 50Kg e < 1.60m: {menos_50kg}")
    print(f" Pessoas < 1.90m e > 100Kg: {altas_e_pesadas}")
