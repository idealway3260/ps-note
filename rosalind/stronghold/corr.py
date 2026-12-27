from Bio import SeqIO

def hamm(s: str, t: str) -> int:
    res = 0
    for i in range(len(s)):
        res += (s[i]!=t[i])
    return res

with open("rosalind_corr.txt", "r") as fin:
    data = list(SeqIO.parse(fin, "fasta"))
ac = []
wa = []
for i in range(len(data)):
    cnt = 0
    for j in range(len(data)):
        if data[i].seq in [data[j].seq, data[j].seq.reverse_complement()]:
            cnt += 1
    if cnt>=2:
        ac.append(data[i].seq)
    else:
        wa.append(data[i].seq)
ans = []
for s in wa:
    for t in ac:
        revc = t.reverse_complement()
        if hamm(s, revc)==1:
            ans.append(f"{s}->{revc}")
            break
        elif hamm(s, t)==1:
            ans.append(f"{s}->{t}")
            break
with open("rosalind_corr_out.txt", "w") as fout:
    fout.write("\n".join(ans))
