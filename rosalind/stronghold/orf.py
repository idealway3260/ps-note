from Bio.Seq import Seq
from Bio import SeqIO

with open("rosalind_orf.txt", "r") as fin:
    data = list(SeqIO.parse(fin, "fasta"))
s = Seq(data[0].seq).transcribe()
t = s.reverse_complement_rna()
ans = set()
for k in [s, t]:
    for j in range(3):
        S = []
        for i in range(j, len(s), 3):
            if k[i:i+3]=="AUG":
                S.append(i)
            if i+3<=len(k) and k[i:i+3] in ["UAA", "UAG", "UGA"]:
                while len(S):
                    ans.add(str(k[S.pop():i].translate()))
with open("rosalind_orf_out.txt", "w") as fout:
    fout.write("\n".join(list(ans)))
