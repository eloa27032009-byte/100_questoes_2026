def q_1():
    cd = int(input('quantos cigarros vc fuma por dia?'))
    tempo = int(input('a qunto tempo?'))
    tc = cd * 365 *tempo
    mp = tc * 10
    dp = mp / 1440
    print(f'voce perdera aproximadamente {dp} dias de vida.')