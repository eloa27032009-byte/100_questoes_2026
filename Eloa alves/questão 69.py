def q_1():
    primeiro = int(input('digite o primeiro termo:'))
    razao = int(input('razao:'))
    soma = 0
    termo = primeiro
    for inicio in range(1,11):
        print(termo, end= " ")
        soma += termo
        termo += razao
    print(f'As somas dos termos é: {soma}')