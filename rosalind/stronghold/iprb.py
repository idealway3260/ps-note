with open("rosalind_iprb.txt", "r") as fin:
    k, m, n = map(int, fin.read().strip().split())
t = k+m+n
tt = t*(t-1)
with open("rosalind_iprb_out.txt", "w") as fout:
    fout.write("{:.3f}".format(1-(n*(n-1)/tt+m*(m-1)/(tt*4)+m*n/tt)))
