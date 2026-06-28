def pangkat(x, y):
    if y == 0: return 1
    else: return x * pangkat(x, y-1)

def faktorial(x):
    if x == 0: return 1
    else: return x * faktorial(x-1)

def permutasi(x, y):
    return faktorial(x)/faktorial(x-y)

def kombinasi(x, y):
    return faktorial(x)/(faktorial(x-y) * faktorial(y))

def proses(x, y):
    temp = y * pangkat(permutasi(x, y)/kombinasi(x, x-y+1), x-y+1)
    if y == x: return temp
    else: return temp + proses(x, y+1)

n = int(input("n: "))
print(proses(n, 1))