def q_1():
    preço = int(input('digite o preço do produto: R$'))
    desconto = preço - (preço * 5 /100)
    print(f'o produto que cuatava R$ {preço}, com 5% de desconto vai custar R$ {desconto}') 