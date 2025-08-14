import random
import time




#player_status
py_HP=100
py_att=15
ps=3
bag=['철 검', '곡괭이', f'포션 x {ps}']
py_weapon='돌 검'

#map
map_every=['마을', '던전', '마왕성']
map_vill=['숙소','광장','대장간','교회','길드']

#ddddd
use=0
move=0
#메모
#'pQ2'는 가방 사용
#'pQ3'는 map_every
#'pQ4'는 map_vill
while True:
    print('장착된 장비: ', py_weapon ,'ㅣ 맵을 열다: 1, 가방을 열다: 0')
    pQ1=int(input())
    if pQ1 == 0:
        while True:
            print('\n')
            use=0
            for i in bag:
                print(i,f'  사용: {use}')
                use += 1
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
    elif pQ1 == 1:
        while True:
            move=0
            for i in map_every:
                print(i, f'  이동: {move}')
                move += 1
            pQ3=int(input('어디로 이동할까요?'))