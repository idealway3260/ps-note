from Bio import SeqIO
from Bio.Align import substitution_matrices

class GlobalAlignment:
    def __init__(self, s, t, gap_penalty = -5):
        self.s = s
        self.t = t
        self.d = gap_penalty
        self._n = len(s)
        self._m = len(t)
        self._DT = [[0]*(self._m+1) for _ in range(self._n+1)]

    def _C(self, s_i, t_j):
        return int(blosum62[s_i, t_j])

    def dp(self):
        for i in range(self._n+1):
            self._DT[i][0] = self.d*i
        for j in range(self._m+1):
            self._DT[0][j] = self.d*j
        for i in range(1, self._n+1):
            for j in range(1, self._m+1):
                self._DT[i][j] = max(
                    self._DT[i-1][j]+self.d, 
                    self._DT[i][j-1]+self.d, 
                    self._DT[i-1][j-1]+self._C(self.s[i-1], self.t[j-1])
                )
        return self._DT[self._n][self._m]

    def trace(self):
        x = self._n
        y = self._m
        ans_s = ""
        ans_t = ""
        while x>0 or y>0:
            if x>0 and self._DT[x][y]-self.d==self._DT[x-1][y]:
                ans_s += self.s[x-1]
                ans_t += "-"
                x -= 1
                continue
            if y>0 and self._DT[x][y]-self.d==self._DT[x][y-1]:
                ans_s += "-"
                ans_t += self.t[y-1]
                y -= 1
                continue
            if x>0 and y>0 and self._DT[x][y]-self._C(self.s[x-1], self.t[y-1])==self._DT[x-1][y-1]:
                ans_s += self.s[x-1]
                ans_t += self.t[y-1]
                x -= 1
                y -= 1
                continue
        return ans_s[::-1], ans_t[::-1]

with open("rosalind_glob.txt", "r") as fin:
    data = list(SeqIO.parse(fin, "fasta"))
blosum62 = substitution_matrices.load("BLOSUM62")
GA = GlobalAlignment(data[0].seq, data[1].seq)
with open("rosalind_glob_out.txt", "w") as fout:
    fout.write(f"{GA.dp()}")
