''''하노이 탑'이라는 유명한 문제'''

'''함수 사용법
f(int(n), x, y, z)하면 n개의 원반을 x기둥에서 y기둥을 통해 z기둥으로 옮기는 방법 출력'''

'''작동방식
재귀함수 사용
n이 1이상이면
    n-1개의 원반을 x기둥에서 z기둥을 통해 y기둥으로 옮김
    n번째 원반을 x기둥에서 z기둥으로 옮김
    n-1개의 원반을 y기둥에서 x기둥을 통해 z기둥으로 옮김'''
def f(n, x, y, z):
    if n>=1:
        f(n-1, x, z, y)
        print(str(n),'을',str(x),'에서',str(z),'로')
        f(n-1, y, x, z)

while True:
    data = input()
    if(data == 'stop'):
        break
    n, x, y, z = data.split()
    f(int(n), x, y, z)