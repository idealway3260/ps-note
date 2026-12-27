with open("rosalind_dna.txt", "r") as fin:
    s = fin.read()
with open("rosalind_dna_out.txt", "w") as fout:
    fout.write(" ".join([str(s.count(base)) for base in "ACGT"]))
