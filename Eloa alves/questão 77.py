def q_1():
    nomes = []
    for i in range(7):
        nome = input(f'digite o {i + 1} nome:')
        nomes.append(nome)
    print('Nomes na ordem:')
    for i in range(6, -1, -1):
        print(nomes[i])
