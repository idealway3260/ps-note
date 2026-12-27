with open("rosalind_fib.txt", "r") as fin:
    n, k = map(int, fin.read().strip().split())
DT = [0 for i in range(0, n)]
DT[0] = 1
DT[1] = 1
for i in range(2, n):
    DT[i] = DT[i-1]+DT[i-2]*k
with open("rosalind_fib_out.txt", "w") as fout:
    fout.write(str(DT[n-1]))
