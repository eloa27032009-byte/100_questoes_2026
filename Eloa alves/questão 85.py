def q_1():
    nomes = []
    sexos = []
    salarios = []
    
    for posicao in range(5):
        nome = input('digite seu nome:')
        sexo = input('qual o seu sexo {m/f}:')
        salario = float(input('digite o seu salario:'))
        
        nomes.append(nome)
        sexos.append(sexo)
        salarios.append(salario)
    
    print('funcionarias que ganham mais de R$5 mil:')
    for posicao in range(5):
        if sexos[posicao] == 'f' and salario[posicao] > 5000:
            print(nomes[posicao], '-', salario[posicao])