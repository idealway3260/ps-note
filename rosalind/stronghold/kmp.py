from Bio import SeqIO

with open("rosalind_kmp.txt", "r") as fin:
    data = list(SeqIO.parse(fin, "fasta"))
s = data[0].seq
pattern = [0 for i in range(len(s))]
j = 0
for i in range(1, len(s)):
    while j>0 and s[i]!=s[j]:
        j = pattern[j-1]
    if s[i]==s[j]:
        j += 1
        pattern[i] = j
with open("rosalind_kmp_out.txt", "w") as fout:
    fout.write(" ".join(map(str, pattern)))
