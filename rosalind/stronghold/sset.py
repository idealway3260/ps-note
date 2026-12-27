with open("rosalind_sset.txt", "r") as fin:
    n = int(fin.read().strip())
ans = 1
for i in range(1, n+1):
    ans = (ans*2)%1000000
with open("rosalind_sset_out.txt", "w") as fout:
    fout.write(str(ans))
