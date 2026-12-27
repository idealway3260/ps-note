from Bio import SeqIO

with open("rosalind_lcsm.txt", "r") as fin:
    data = list(SeqIO.parse(fin, "fasta"))
data.sort(key=lambda k: len(k.seq))
S = set()
for i in range(len(data[0].seq)):
    for j in range(i+1, len(data[0].seq)):
        S.add(data[0].seq[i:j])
S = sorted(S, key=lambda k: -len(k))
ans = ""
for sub in S:
    cnt = 0
    for i in range(1, len(data)):
        if data[i].seq.find(sub)>=0:
            cnt += 1
        else:
            break
    if cnt==len(data)-1:
        ans = sub
        break
with open("rosalind_lcsm_out.txt", "w") as fout:
    fout.write(str(ans))
