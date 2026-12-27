with open("rosalind_subs.txt", "r") as fin:
    s, t = fin.read().strip().split()
ans = []
for i in range(len(s)-len(t)+1):
    if s[i:i+len(t)]==t:
        ans.append(str(i+1))
with open("rosalind_subs_out.txt", "w") as fout:
    fout.write(" ".join(ans))
