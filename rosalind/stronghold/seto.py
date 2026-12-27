with open("rosalind_seto.txt", "r") as fin:
    n = int(fin.readline().strip())
    A = set(map(int, fin.readline().strip()[1:-1].split(", ")))
    B = set(map(int, fin.readline().strip()[1:-1].split(", ")))
U = set(i for i in range(1, n+1))
with open("rosalind_seto_out.txt", "w") as fout:
    for S in [A|B, A&B, A-B, B-A, U-A, U-B]:
        fout.write(f"{S}\n")
