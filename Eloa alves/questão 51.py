def q_1():
    validador = 1
    maior_preço = 0
    menor_preço = 0
    while validador <= 8:
         produto = int(input('Digita o valor do produto: '))
         validador = validador + 1
         if produto > maior_preço:
             maior_preço = produto
         if produto > menor_preço:
             menor_preço = produto
    print(f'o maior preço lido foi: R${maior_preço}')
    print(f'o menor preço lido foi: R${menor_preço}')