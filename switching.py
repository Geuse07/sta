
ps=3
bag=['철 검', '곡괭이', f'포션 x {ps}']
py_weapon='돌 검'
num=0

while True:
    pQ1=int(input('길을 가다: 1, 가방을 열다: 0'))
    while True:
        if pQ1 == 0:
            num=0
            for i in bag:
                print(i,f'  사용: {num}')
                num += 1
            pQ2=int(input('가방을 닫다: 3'))
            if pQ2 == 3:
                break
            else:
                ch=bag[pQ2]
                if ch == f'포션 x {ps}':
                    print('체력이 20 올랐다.')
                    ps -= 1
                else:
                    bag.append(py_weapon)
                    py_weapon=ch
                    bag.remove(pQ2)
        
        

