import io
import requests
from Bio import SeqIO

with open(f"rosalind_mprt.txt", "r") as fin:
    IDs = list(fin.read().strip().split("\n"))
ans = []
with requests.Session() as session:
    for id in IDs:
        uniprot_id = id[:6]
        res = session.get(f"http://www.uniprot.org/uniprot/{uniprot_id}.fasta")
        seq = SeqIO.read(io.StringIO(res.text), "fasta").seq
        m = []
        for i in range(len(seq)-2):
            if seq[i]=='N' and seq[i+1]!='P' and (seq[i+2]=='S' or seq[i+2]=='T'):
                m.append(str(i+1))
        if len(m):
            ans.append(f"{id}\n{" ".join(m)}")
with open(f"rosalind_mprt_out.txt", "w") as fout:
    fout.write("\n".join(ans))
