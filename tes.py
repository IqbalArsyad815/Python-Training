m1 = int(input("Baris matriks A: "))
m2 = int(input("Kolom matriks A & baris matriks B: "))
m3 = int(input("Kolom matriks B: "))
A = [[0 for _ in range(m2)] for _ in range(m1)]
B = [[0 for _ in range(m3)] for _ in range(m2)]
C = [[0 for _ in range(m3)] for _ in range(m1)]

for i in range(m1):
    for j in range(m2):
        A[i][j] = float(input(f"Elemen matriks A baris {i+1} kolom {j+1}: "))

for i in range(m2):
    for j in range(m3):
        B[i][j] = float(input(f"Elemen matriks B baris {i+1} kolom {j+1}: "))

for i in range(m1):
    for j in range(m3):
        t = 0
        for k in range(m2):
            t += A[i][k] * B[k][j]
        C[i][j] = t

for i in range(m1):
    for j in range(m3):
        print(C[i][j], end="\t")
    print("")
