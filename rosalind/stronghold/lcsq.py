from Bio import SeqIO

with open("rosalind_lcsq.txt", "r") as fin:
    data = list(SeqIO.parse(fin, "fasta"))
s = data[0].seq
t = data[1].seq
DT = [[0 for j in range(len(t)+1)] for i in range(len(s)+1)]
for i in range(len(s)-1, -1, -1):
    for j in range(len(t)-1, -1, -1):
        if s[i]==t[j]:
            DT[i][j] = DT[i+1][j+1]+1
        else:
            DT[i][j] = max(DT[i+1][j], DT[i][j+1])
i = 0
j = 0
ans = str()
while i<len(s) and j<len(t):
    if s[i]==t[j]:
        ans += s[i]
        i += 1
        j += 1
    elif DT[i][j+1]==DT[i][j]:
        j += 1
    else:
        i += 1
with open("rosalind_lcsq_out.txt", "w") as fout:
    fout.write(ans)
