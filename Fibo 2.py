B = [[1, 0], [0, 1]]

n = int(input("n: "))
for i in range(n):
    atas = [B[0][0] + B[0][1], B[0][0]]
    bawah = [B[1][0] + B[1][1], B[1][0]]
    B = [atas, bawah]
    print(B[1][0], end = " ")