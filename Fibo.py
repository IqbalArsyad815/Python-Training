f = [1, 1]

def fibo(n, i = 0):
    global f
    if 2 <= i <= n-1:
        f.append(f[i-1]+f[i-2])
    if i < n:
        print(f[i], end = " ")
        fibo(n, i+1)

n = int(input("n: "))
fibo(n = n)