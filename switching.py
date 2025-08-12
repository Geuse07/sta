
ps=3
bag=['철 검', '곡괭이', f'포션 x {ps}']
py_weapon='돌 검'
num=0

while True:
    print('장착된 장비: ', py_weapon ,'ㅣ 길을 가다: 1, 가방을 열다: 0')
    pQ1=int(input())
    while True:
        if pQ1 == 0:
            num=0
            for i in bag:
                print(i,f'  사용: {num}')
                num += 1
            pQ2=int(input('가방을 닫다: 3 \n'))
            if pQ2 == 3:
                break
            else:
                try:
                    ch=bag[pQ2]
                    if '포션' in ch:
                        print('체력이 20 올랐다.')
                        ps -= 1
                        if ps > 0:
                            bag[pQ2] = f'포션 x {ps}'
                        else:
                            bag.pop(pQ2)
                    else:
                        bag.append(py_weapon)
                        py_weapon=ch
                        bag.pop(pQ2)
                except:
                    print('잘못된 입력입니다')
        else:
            break
        
        

