from Bio import SeqIO

def dp():
    for i in range(0, n+1):
        DT[i][0] = i
    for j in range(0, m+1):
        DT[0][j] = j
    for i in range(1, n+1):
        for j in range(1, m+1):
            DT[i][j] = min(DT[i-1][j-1]+(s[i-1]!=t[j-1]), DT[i-1][j]+1, DT[i][j-1]+1)
    return DT[n][m]

def trace():
    x, y = n, m
    ans_s = ""
    ans_t = ""
    while x>0 or y>0:
        if x>0 and DT[x][y]-1==DT[x-1][y]:
            ans_s += s[x-1]
            ans_t += "-"
            x -= 1
        elif y>0 and DT[x][y]-1==DT[x][y-1]:
            ans_s += "-"
            ans_t += t[y-1]
            y -= 1
        elif x>0 and y>0 and DT[x][y]-int(s[x-1]!=t[y-1])==DT[x-1][y-1]:
            ans_s += s[x-1]
            ans_t += t[y-1]
            x -= 1
            y -= 1
    return ans_s[::-1], ans_t[::-1]

with open("rosalind_edta.txt", "r") as fin:
    data = list(SeqIO.parse(fin, "fasta"))
s, t = data[0].seq, data[1].seq
n, m = len(s), len(t)
DT = [[0]*(m+1) for _ in range(n+1)]
ans_n = dp()
ans_s, ans_t = trace()
with open("rosalind_edta_out.txt", "w") as fout:
    fout.write(f"{ans_n}\n{ans_s}\n{ans_t}\n")
