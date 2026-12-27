with open("rosalind_inod.txt", "r") as fin:
    n = int(fin.read().strip())
with open("rosalind_inod_out.txt", "w") as fout:
    fout.write(str(n-2))
