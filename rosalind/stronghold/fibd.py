def f(n, m):
    if chk[n][m]!=0:
        return memo[n][m]
    chk[n][m] = 1
    if m==M:
        return 0
    if n==N-1:
        memo[n][m] = 1
    else:
        memo[n][m] = f(n+1, m+1)+(f(n+1, 0) if m>=1 else 0)
    return memo[n][m]

with open("rosalind_fibd.txt", "r") as fin:
    N, M = map(int, fin.read().split())
memo = [[0]*(M+2) for _ in range(N+2)]
chk = [[0]*(M+2) for _ in range(N+2)]
with open("rosalind_fibd_out.txt", "w") as fout:
    fout.write(str(f(0, 0)))
