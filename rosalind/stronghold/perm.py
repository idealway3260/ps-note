import math
from itertools import permutations

with open("rosalind_perm.txt", "r") as fin:
    n = int(fin.read().strip())
ans = [str(math.factorial(n))]
for t in permutations([str(i) for i in range(1, n+1)]):
    ans.append(" ".join(t))
with open("rosalind_perm_out.txt", "w") as fout:
    fout.write("\n".join(ans))
