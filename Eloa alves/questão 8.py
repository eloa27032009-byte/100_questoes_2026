def q_1():
    metros = float(input('digite uma distáncia em metros'))
    print(f'a distáncia de {metros} corresponde a: ')
    
    km = metros / 1000
    hm = metros / 100
    dam = metros / 10
    dm = metros * 10
    mm = metros * 100
    cm =  metros * 100
    
    print(f' {km}km')
    print(f' {hm}hm')
    print(f' {dam}dam')
    print(f'{dm}dm')
    print(f'{mm}mm')
    print(f'{cm}cm')