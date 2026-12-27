with open("rosalind_rna.txt", "r") as fin:
    t = fin.read()
with open("rosalind_rna_out.txt", "w") as fout:
    fout.write(t.replace('T', 'U'))
