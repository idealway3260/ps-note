with open("rosalind_mrna.txt", "r") as fin:
    s = fin.read().strip()
cnt = {
    'F': 2, 'L': 6, 'I': 3, 'V': 4,
    'S': 6, 'P': 4, 'T': 4, 'A': 4,
    'Y': 2, 'H': 2, 'N': 2, 'D': 2,
    '*': 3, 'Q': 2, 'K': 2, 'E': 2,
    'C': 2, 'R': 6, 'G': 4, 'M': 1, 'W': 1
}
ans = cnt['*']
for p in s:
    ans = (ans*cnt[p])%1000000
with open("rosalind_mrna_out.txt", "w") as fout:
    fout.write(str(ans))
