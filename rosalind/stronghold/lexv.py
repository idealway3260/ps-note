ans = []
res = []

def f(k):
    if len(res):
        ans.append("".join(res))
    if k==n:
        return
    for t in A:
        res.append(t)
        f(k+1)
        res.pop()

with open("rosalind_lexv.txt", "r") as fin:
    A = list(fin.readline().strip().split())
    n = int(fin.readline().strip())
f(0)
with open("rosalind_lexv_out.txt", "w") as fout:
    fout.write("\n".join(ans))
