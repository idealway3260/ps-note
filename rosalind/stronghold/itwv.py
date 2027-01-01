from functools import cache

@cache
def f(k, a, b):
    if a+b==len(t)+len(u):
        return True
    if a<len(t) and s[k+a+b]==t[a] and f(k, a+1, b):
        return True
    if b<len(u) and s[k+a+b]==u[b] and f(k, a, b+1):
        return True
    return False

def g():
    for k in range(len(s)-len(t)-len(u)+1):
        f.cache_clear()
        if f(k, 0, 0):
            return 1
    return 0

with open("rosalind_itwv.txt", "r") as fin:
    s = fin.readline().strip()
    n = list(fin.read().strip().split("\n"))
M = [[0]*len(n) for _ in range(len(n))]
for i, t in enumerate(n):
    for j, u in enumerate(n):
        M[i][j] = g()
with open("rosalind_itwv_out.txt", "w") as fout:
    fout.write("\n".join([" ".join(map(str, a)) for a in M]))
