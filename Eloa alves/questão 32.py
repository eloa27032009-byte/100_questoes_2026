def q_1():
    import random
    numero = random.randint(1,5)
    palpite = int(input(f'tente adivinhar o numero de (1,5):'))
    if palpite ==  numero:
        print('Parabéns! vc acerto')
    else:
        print(f'vc errou! o numero correto era {numero}')