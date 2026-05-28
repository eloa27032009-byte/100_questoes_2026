def q_1():
    def maior(a,b):
        if a > b:
            print('o maior valor e:')
        if b > a:
            print('o maior valor e:', b)
        else:
            print('os dois calores são iguais.')
            
    v1 = int(input('digite o primeiro valor:'))
    v2 = int(input('digite o segundo valor:'))
    
    maior(v1,v2)