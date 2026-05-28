def q_1():
    import random
    sorteio = random.randint(1,3)
    if sorteio == 1:
        computador = "pedra"
    elif sorteio == 2:
        computador = "papel"
    else:
        computador = "tesoura"
    print(f"Resultado: O computador escolheu {computador}")