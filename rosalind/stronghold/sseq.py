from Bio import SeqIO

with open("rosalind_sseq.txt", "r") as fin:
    data = list(SeqIO.parse(fin, "fasta"))
ans = []
j = 0
for i in range(len(data[0].seq)):
    if j>=len(data[1].seq):
        break
    if data[0].seq[i]==data[1].seq[j]:
        ans.append(str(i+1))
        j += 1
with open("rosalind_sseq_out.txt", "w") as fout:
    fout.write(" ".join(ans))
