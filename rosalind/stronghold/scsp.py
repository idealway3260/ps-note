def lcs(s, t):
    n, m = len(s), len(t)
    DT = [[0]*(m+1) for i in range(n+1)]
    for i in range(n-1, -1, -1):
        for j in range(m-1, -1, -1):
            if s[i]==t[j]:
                DT[i][j] = DT[i+1][j+1]+1
            else:
                DT[i][j] = max(DT[i+1][j], DT[i][j+1])
    i, j = 0, 0
    res = ""
    while i<n and j<m:
        if s[i]==t[j]:
            res += s[i]
            i += 1
            j += 1
        elif DT[i][j+1]==DT[i][j]:
            j += 1
        else:
            i += 1
    return res

with open("rosalind_scsp.txt", "r") as fin:
    s = fin.readline().strip()
    t = fin.readline().strip()
u = lcs(s, t)
i, j = 0, 0
ans = ""
for k in range(len(u)):
    while s[i]!=u[k]:
        ans += s[i]
        i += 1
    while t[j]!=u[k]:
        ans += t[j]
        j += 1
    ans += u[k]
    i += 1
    j += 1
with open("rosalind_scsp_out.txt", "w") as fout:
    fout.write(ans+s[i:]+t[j:])
