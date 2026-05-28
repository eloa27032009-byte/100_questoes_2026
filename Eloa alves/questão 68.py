def q_1():
    qtd_mulheres = 0
    qtd_homens_mais100 = 0
    soma_peso_mulheres = 0
    maior_peso_homens = 0 
    for i in range(1, 9):
        print(f'----- {i}ª pessoa -----')
        sexo = input("Sexo (M/F): ").upper()
        peso = float(input("Peso (kg): "))
        if sexo == "F":
            qtd_mulheres += 1
            soma_peso_mulheres += peso
        else:
            if peso > 100:
                qtd_homens_mais100 += 1
            if peso > maior_peso_homens:
                maior_peso_homens = peso
    print(f'Mulheres cadastradas: {qtd_mulheres}')
    print(f'Homens com mais de 100kg: {qtd_homens_mais100}')
    
    if qtd_mulheres > 0:
        print(f"Média de peso das mulheres: {soma_peso_mulheres/qtd_mulheres:}kg")
    else:
        print("Nenhuma mulher cadastrada")
    
    if maior_peso_homens > 0:
        print(f"Maior peso entre os homens: {maior_peso_homens}kg")