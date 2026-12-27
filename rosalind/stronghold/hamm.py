with open("rosalind_hamm.txt", "r") as fin:
    s, t = fin.read().strip().split('\n')
ans = 0
for i in range(len(s)):
    ans += (s[i]!=t[i])
with open("rosalind_hamm_out.txt", "w") as fout:
    fout.write(str(ans))
