from Bio import SeqIO

M = {}
res = []

def lexf(A, n, k):
    if k==n:
        M["".join(res)] = 0
        return
    for t in A:
        res.append(t)
        lexf(A, n, k+1)
        res.pop()

with open("rosalind_kmer.txt", "r") as fin:
    data = list(SeqIO.parse(fin, "fasta"))
s = data[0].seq
k = 4
lexf(['A', 'C', 'G', 'T'], k, 0)
for i in range(len(s)-k+1):
    M[s[i:i+k]] += 1
with open("rosalind_kmer_out.txt", "w") as fout:
    fout.write(" ".join(map(str, M.values())))
