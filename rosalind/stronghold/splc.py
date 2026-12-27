from Bio import SeqIO

with open("rosalind_splc.txt", "r") as fin:
    data = list(SeqIO.parse(fin, "fasta"))
for i in range(1, len(data)):
    data[0].seq = data[0].seq.replace(data[i].seq, "")
with open("rosalind_splc_out.txt", "w") as fout:
    fout.write(str(data[0].seq.transcribe().translate(to_stop=True)))
