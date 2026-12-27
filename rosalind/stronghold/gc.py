from Bio import SeqIO

with open("rosalind_gc.txt", "r") as fin:
    data = list(SeqIO.parse(fin, "fasta"))
data_gc = []
for entry in data:
    gc = (entry.seq.count('G')+entry.seq.count('C'))/len(entry.seq)*100
    data_gc.append((entry.id, gc))
data_gc.sort(key=lambda k: -k[1])
with open("rosalind_gc_out.txt", "w") as fout:
    fout.write("{}\n{:.3f}".format(data_gc[0][0], data_gc[0][1]))
