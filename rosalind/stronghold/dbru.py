from Bio.Seq import Seq

with open("rosalind_dbru.txt", "r") as fin:
    S = set()
    while True:
        buf = fin.readline()
        if not buf:
            break
        s = Seq(buf.strip())
        k = len(s)-1
        S.add(s)
        S.add(s.reverse_complement())
with open("rosalind_dbru_out.txt", "w") as fout:
    for r in S:
        fout.write(f"({r[0:k]}, {r[1:k+1]})\n")
