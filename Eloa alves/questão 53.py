def q_1():
    validador = 0
    idade = 0
    homem = 0
    mulher = 0
    media_homem = 0
    mulher_mais_20 = 0
    idade_grupo = 0
    while validador <= 5:
        idade = int(input('idade:'))
        sexo = input('sexo (m/f)')
        
    media_homem = media_homem + 1
        
    if sexo == "m":
        homem = homem + 1
    if sexo == "f":
        mulher = mulher + 1
    if idade > 20:
        mulher_mais_20 = mulher_mais_20 + 1
        validador = validador + 1
        idade_grupo = idade_grupo / 5
    else:
        print('Aviso: Sexo invalido. Use m ou f')
    
    print(f"a) Homens cadastrados: {homem}")
    print(f"b) Mulheres cadastradas: {mulher}")
    print(f"c) Média de idade do grupo: {idade_grupo:}")
    print(f"d) Média de idade dos homens: {media_homens:}")
    print(f"e) Mulheres com mais de 20 anos: {mulheres_mais_20}")