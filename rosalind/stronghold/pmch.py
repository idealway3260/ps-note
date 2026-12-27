import math
from Bio import SeqIO

with open("rosalind_pmch.txt", "r") as fin:
    entry = SeqIO.read(fin, "fasta")
a = entry.seq.count('A')
b = entry.seq.count('G')
with open("rosalind_pmch_out.txt", "w") as fout:
    fout.write(str(math.factorial(a)*math.factorial(b)))
