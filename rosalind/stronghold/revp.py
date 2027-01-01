from Bio import SeqIO
from Bio.Seq import Seq

with open("rosalind_revp.txt", "r") as fin:
    entry = SeqIO.read(fin, "fasta")
s = Seq(entry.seq)
ans = []
for i in range(0, len(s)):
    for j in range(4, min(12, len(s)-i)+1):
        if s[i:i+j]==s[i:i+j].reverse_complement():
            ans.append(f"{i+1} {j}")
with open("rosalind_revp_out.txt", "w") as fout:
    fout.write("\n".join(ans))
