from math import perm

with open("rosalind_pper.txt", "r") as fin:
    n, k = map(int, fin.read().strip().split())
with open("rosalind_pper_out.txt", "w") as fout:
    fout.write(str(perm(n, k)%1000000))
