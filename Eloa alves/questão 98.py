def q_1():
    def supersomador(a, b ):
        soma = 0
        
        for i in range(a,b +1):
            soma += i
            
        return soma
    print('supersomador(5, 9) =',supersomador(5, 9))
    print('supersomador(11, 18) =',supersomador(11, 18))