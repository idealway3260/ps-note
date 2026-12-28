with open("rosalind_iev.txt", "r") as fin:
    k = list(map(int, fin.read().strip().split()))
pr = [1, 1, 1, 0.75, 0.5, 0]
with open("rosalind_iev_out.txt", "w") as fout:
    fout.write(str(sum(2*k[i]*pr[i] for i in range(6))))
