from Bio import SeqIO

with open("rosalind_long.txt", "r") as fin:
    data = list(SeqIO.parse(fin, "fasta"))
indegree = [0 for i in range(len(data))]
G = [[] for i in range(len(data))]
for i in range(len(data)):
    for j in range(i+1, len(data)):
        l = min(len(data[i].seq), len(data[j].seq))
        for k in range(l//2, l):
            if data[i].seq[-k:]==data[j].seq[:k]:
                indegree[j] += 1
                G[i].append((j, k))
            if data[j].seq[-k:]==data[i].seq[:k]:
                indegree[i] += 1
                G[j].append((i, k))
curr = indegree.index(0)
ans = data[curr].seq
for i in range(len(data)-1):
    ans += data[G[curr][0][0]].seq[G[curr][0][1]:]
    curr = G[curr][0][0]
with open("rosalind_long_out.txt", "w") as fout:
    fout.write(str(ans))
