ans = []
res = []

def f(A, n, k):
    if k==n:
        ans.append("".join(res))
        return
    for t in A:
        res.append(t)
        f(A, n, k+1)
        res.pop()

with open("rosalind_lexf.txt", "r") as fin:
    A = list(fin.readline().strip().split())
    n = int(fin.readline().strip())
f(A, n, 0)
with open("rosalind_lexf_out.txt", "w") as fout:
    fout.write("\n".join(ans))
