from Bio import SeqIO

with open("rosalind_tran.txt", "r") as fin:
    data = list(SeqIO.parse(fin, "fasta"))
s1 = data[0].seq
s2 = data[1].seq
a = 0
b = 0
for i in range(len(s1)):
    if (s1[i]=='A' and s2[i]=='G') or (s1[i]=='G' and s2[i]=='A'):
        a += 1
    if (s1[i]=='C' and s2[i]=='T') or (s1[i]=='T' and s2[i]=='C'):
        a += 1
    if s1[i] in ['A', 'G'] and s2[i] in ['C', 'T']:
        b += 1
    if s1[i] in ['C', 'T'] and s2[i] in ['A', 'G']:
        b += 1
with open("rosalind_tran_out.txt", "w") as fout:
    fout.write("{:.3f}".format(a/b))
