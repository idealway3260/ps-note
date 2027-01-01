from Bio import SeqIO
from functools import cache

@cache
def f(x, y):
    if x>=len(s):
        return len(t)-y
    if y>=len(t):
        return len(s)-x
    return min(f(x+1, y+1)+(s[x]!=t[y]), f(x+1, y)+1, f(x, y+1)+1)
    
with open("rosalind_edit.txt", "r") as fin:
    data = list(SeqIO.parse(fin, "fasta"))
s, t = data[0].seq, data[1].seq
with open("rosalind_edit_out.txt", "w") as fout:
    fout.write(f"{f(0, 0)}")
