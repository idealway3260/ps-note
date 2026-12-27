from math import log10

with open("rosalind_prob.txt", "r") as fin:
    s = fin.readline().strip()
    A = list(map(float, fin.readline().strip().split()))
a = s.count('G')+s.count('C')
b = len(s)-a
B = []
for x in A:
    B.append(a*log10(x/2)+b*log10((1-x)/2))
with open("rosalind_prob_out.txt", "w") as fout:
    for x in B:
        fout.write(f"{x:.3f} ")
