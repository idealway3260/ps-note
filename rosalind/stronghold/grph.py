from Bio import SeqIO

with open("rosalind_grph.txt", "r") as fin:
    data = list(SeqIO.parse(fin, "fasta"))
ans = []
for i in range(len(data)):
    for j in range(i+1, len(data)):
        if data[i].seq[-3:]==data[j].seq[:3]:
            ans.append(f"{data[i].id} {data[j].id}")
        if data[j].seq[-3:]==data[i].seq[:3]:
            ans.append(f"{data[j].id} {data[i].id}")
with open("rosalind_grph_out.txt", "w") as fout:
    fout.write("\n".join(ans))
