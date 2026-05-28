def q_1():
    nomes = []
    idades = []
    for numero in range(9):
        nome = input('digite seu nome":')
        idade =int(input('digite sua idade:'))
        nomes.append(nome)
        idades.append(idade)
    print('pessoas menores de idade:')
    for numero in range(9):
        if idades[numero] < 18:
            print(nomes[numero], '-', idades [numero], 'anos')