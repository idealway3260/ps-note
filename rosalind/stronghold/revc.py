with open("rosalind_revc.txt", "r") as fin:
    s = fin.read().strip()
with open("rosalind_revc_out.txt", "w") as fout:
    fout.write(s[::-1].translate(str.maketrans("ATGC", "TACG")))
