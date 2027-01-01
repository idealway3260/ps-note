import math

with open("rosalind_aspc.txt", "r") as fin:
    n, m = map(int, fin.read().split())
with open("rosalind_aspc_out.txt", "w") as fout:
    fout.write(str(sum(math.comb(n, k) for k in range(m, n+1))%1000000))
