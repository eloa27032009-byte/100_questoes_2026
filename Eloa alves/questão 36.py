def q_1():
    horas = float(input('quantas horas de atividade fisica voce fez por mes?:'))
    if horas <= 10:
        pontos = horas * 2
    elif horas <= 20:
        pontos = horas * 5
    else:
        pontos = horas * 10
    dinheiro = pontos * 0.05
    print(f'total de pontos:{pontos}')
    print(f'dinheiro ganhado:{dinheiro}')