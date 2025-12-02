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