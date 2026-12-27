from Bio import SeqIO

with open("rosalind_cons.txt", "r") as fin:
    data = list(SeqIO.parse(fin, "fasta"))
    m = len(data[0].seq)
M = {}
for base in "ATGC":
    M[base] = [0 for i in range(m)]
ans = ""
for j in range(m):
    t = 'A'
    for i in range(len(data)):
        M[data[i][j]][j] += 1
        if M[t][j]<M[data[i][j]][j]:
            t = data[i][j]
    ans += t
with open("rosalind_cons_out.txt", "w") as fout:
    fout.write(f"{ans}\n")
    for base in "ACGT":
        fout.write(f"{base}: {" ".join(map(str, M[base]))}\n")
