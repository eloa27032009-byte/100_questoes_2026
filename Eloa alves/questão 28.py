def q_1():
    largura = float(input('digite a largura do terreno:'))
    comprimento = float(input('digite o comprimento do terreno:'))
    area = largura * comprimento
    if area > 100:
        print(f'terreno popular')
    if area <= 500:
        print(f'terreno master')
    else:
        print(f'terreno vip')