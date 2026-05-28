def q_1():
    distancia = float(input('qual a distancia da viagem em Km:'))
    if distancia <= 200:
        preco = distancia * 0.50
    else:
        preco = distancia * 0.45
    print(f'o valor da sua passagem será R$ {preco}')