def q_1():
    peso = float(input('digite seu peso (kg):'))
    altura = float(input('digite a sua altura:'))
    imc = peso / (altura ** 2)
    print(f'seu imc é {imc}')
    if imc < 18.5:
        print('classificação: Abaixo do peso')
    elif imc < 25:
        print('classificação: Peso ideal')
    elif imc < 30:
        print('classificação: Sobrepeso')
    elif imc < 40:
        print('classificação: Obesidade')
    else:
        print('classificação: Obesidade mórbida')