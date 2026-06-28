n = int(input("n: "))
b = [True]*(n+1)

for i in range(2, n+1):
    for j in range(i+i, n+1, i):
        b[j] = False

for i in range(2, n+1):
    if b[i] == True: print(i, end = " ")