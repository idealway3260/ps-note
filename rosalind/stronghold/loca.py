from Bio import SeqIO
from Bio.Align import substitution_matrices

class LocalAlignment:
    def __init__(self, s, t, gap_penalty = -5):
        self.s = s
        self.t = t
        self.d = gap_penalty
        self._n = len(s)
        self._m = len(t)
        self._DT = [[0]*(self._m+1) for _ in range(self._n+1)]

    def _C(self, s_i, t_j):
        return int(pam250[s_i, t_j])

    def dp(self):
        for i in range(self._n+1):
            self._DT[i][0] = 0
        for j in range(self._m+1):
            self._DT[0][j] = 0
        res = 0
        self._x = self._y = -1
        for i in range(1, self._n+1):
            for j in range(1, self._m+1):
                self._DT[i][j] = max(
                    0,
                    self._DT[i-1][j]+self.d, 
                    self._DT[i][j-1]+self.d, 
                    self._DT[i-1][j-1]+self._C(self.s[i-1], self.t[j-1])
                )
                if res<self._DT[i][j]:
                    self._x = i
                    self._y = j
                    res = self._DT[i][j]
        return res

    def trace(self):
        x = self._x
        y = self._y
        ans_s = ""
        ans_t = ""
        while self._DT[x][y]!=0 and (x>0 or y>0):
            if x>0 and self._DT[x][y]-self.d==self._DT[x-1][y]:
                ans_s += self.s[x-1]
                x -= 1
                continue
            if y>0 and self._DT[x][y]-self.d==self._DT[x][y-1]:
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

with open("rosalind_loca.txt", "r") as fin:
    data = list(SeqIO.parse(fin, "fasta"))
pam250 = substitution_matrices.load("PAM250")
LA = LocalAlignment(data[0].seq, data[1].seq)
ans_n = LA.dp()
ans_s, ans_t = LA.trace()
with open("rosalind_loca_out.txt", "w") as fout:
    fout.write(f"{ans_n}\n{ans_s}\n{ans_t}")
