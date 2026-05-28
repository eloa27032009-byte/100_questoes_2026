def q_1():
    def media(nota_1, nota_2):
        soma = nota_1 + nota_2
        media = soma / 2
        
        return media
    def situacao(media):
        if media >= 5:
            return 'aprovado'
        if media <= 5:
            return 'recuperacao'
        else:
            return 'reprovado'
    nota_1 = float(input("Digite a primeira nota: "))
    nota_2 = float(input("Digite a segunda nota: "))   
    media_final = media(nota_1,nota_2)
    situacao_aluno = situacao(media_final)
    print('media: {media_final}:')
    print(f'situação: {situacao_aluno}')