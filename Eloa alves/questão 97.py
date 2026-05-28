def q_1():
    def maior(a,b,c):
        if a >= b and a >= c:
            return a
        if b > c:
            return b
        else:
            return c
    v1 = int(input('digite o primeiro valor:'))
    v2 = int(input('digite o segundo valor:'))
    v3 = int(input('digite o terceiro valor:'))
    print('maior', maior (v1,v2,v3))