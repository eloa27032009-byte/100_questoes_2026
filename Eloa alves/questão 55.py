def q_1():
    import random
    numero = random.randint(1,10)
    validador = 0
    while  validador <= 4:
        palpite = int(input(f'tente adivinhar o numero de (1,10):'))
        if palpite ==  numero:
            print('Parabéns! vc acerto')
            break
        else:
            print(f'vc errou! o numero correto era {numero}')
        validador += 1