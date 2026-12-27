from math import comb, pow

with open("rosalind_lia.txt", "r") as fin:
    k, N = map(int, fin.read().strip().split())
ans = 0
for i in range(N, (1<<k)+1):
    ans += comb(1<<k, i)*pow(0.25, i)*pow(0.75, (1<<k)-i)
with open("rosalind_lia_out.txt", "w") as fout:
    fout.write(f"{ans:.3f}")
