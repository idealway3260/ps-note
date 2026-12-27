from Bio.Seq import Seq

with open("rosalind_prot.txt", "r") as fin:
    s = fin.read().strip()
a = s.find("AUG")
ans = ""
for b in range(a, len(s), 3):
    if b+3<=len(s) and s[b:b+3] in ["UAA", "UAG", "UGA"]:
        ans = Seq(s[a:b]).translate()
        break
with open("rosalind_prot_out.txt", "w") as fout:
    fout.write(str(ans))
