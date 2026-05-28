def q_1():
    seg1 = float(input('digite o primeiro segmento:'))
    seg2 = float(input('digite o segundo segmento:'))
    seg3 = float(input('digite o terceiro segmento:'))
    if seg1 < seg2  + seg3 and seg2 < seg1 + seg3 and seg3 < seg1 + seg2:
        print(f'e possivel forma um triangulo')
    else:
        print(f'não e possivel forma um triangulo')