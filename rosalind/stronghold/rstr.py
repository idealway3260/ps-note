with open("rosalind_rstr.txt", "r") as fin:
    N, x = fin.readline().split()
    N, x = int(N), float(x)
    s = fin.readline().strip()
p = 1.0
for i in range(len(s)):
    if s[i]=='G' or s[i]=='C':
        p *= x/2
    else:
        p *= (1-x)/2
with open("rosalind_rstr_out.txt", "w") as fout:
    fout.write(f"{1-(1-p)**N:.3f}")
