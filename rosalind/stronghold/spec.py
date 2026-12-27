with open("rosalind_spec.txt", "r") as fin:
    L = list(map(float, fin.read().split("\n")))
mass = [
    [71.037, 'A'], [103.009, 'C'], [115.026, 'D'],
    [129.042, 'E'], [147.068, 'F'], [57.021, 'G'],
    [137.058, 'H'], [113.084, 'I'], [128.094, 'K'],
    [131.040, 'M'], [114.042, 'N'], [97.052, 'P'],
    [128.058, 'Q'], [156.101, 'R'], [87.032, 'S'],
    [101.047, 'T'], [99.068, 'V'], [186.079, 'W'],
    [163.063, 'Y']
]
ans = ""
for i in range(1, len(L)):
    ans += min(mass, key=lambda k: abs(k[0]-L[i]+L[i-1]))[1]
with open("rosalind_spec_out.txt", "w") as fout:
    fout.write(ans)
