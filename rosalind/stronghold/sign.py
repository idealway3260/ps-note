res = []
ans = []

def f(k):
    if k==n:
        ans.append(" ".join(map(str, res)))
        return
    for i in range(n):
        if not visited[i]:
            visited[i] = True
            res.append(-(i+1))
            f(k+1)
            res.pop()
            res.append(i+1)
            f(k+1)
            res.pop()
            visited[i] = False

with open("rosalind_sign.txt", "r") as fin:
    n = int(fin.read().strip())
visited = [False for _ in range(n)]
f(0)
with open("rosalind_sign_out.txt", "w") as fout:
    fout.write(f"{len(ans)}\n{"\n".join(ans)}")
