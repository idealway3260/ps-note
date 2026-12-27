from Bio import SeqIO

with open("rosalind_pdst.txt", "r") as fin:
    data = list(SeqIO.parse(fin, "fasta"))
n = len(data)
D = [[0]*n for _ in range(n)]
for i, s in enumerate(data):
    for j, t in enumerate(data):
        D[i][j] = sum(1 for k in range(len(s)) if s[k]!=t[k])/len(s)
ans = [" ".join([f"{D[i][j]:.3f}" for j in range(n)]) for i in range(n)]
with open("rosalind_pdst_out.txt", "w") as fout:
    fout.write("\n".join(ans))
