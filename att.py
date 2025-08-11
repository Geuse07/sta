import random

k=40

while True:

    L=input('공격')
    a=random.randint(1,6)
    print(a,'데미지가 들어감')
    k=k-a
    print(k)
    if k <= 0:
        k=0
        break
print('*괴물은 쓰러졌다!*')



