class Trie:
    n = 0
    def __init__(self):
        self.child_ = [None for _ in range(26)]
        self.is_leaf_ = False
        Trie.n += 1
        self.id = Trie.n
    def insert(self, s, k):
        if len(s)==k:
            self.is_leaf_ = True
            return
        t = ord(s[k])-ord('A')
        if not self.child_[t]:
            self.child_[t] = Trie()
        self.child_[t].insert(s, k+1)

def my_print(trie):
    res = ""
    for i in range(26):
        if trie.child_[i]:
            res += f"{trie.id} {trie.child_[i].id} {chr(ord('A')+i)}\n"
            res += my_print(trie.child_[i])
    return res

with open("rosalind_trie.txt", "r") as fin:
    data = list(fin.read().strip().split("\n"))
trie = Trie()
for s in data:
    trie.insert(s, 0)
with open("rosalind_trie_out.txt", "w") as fout:
    fout.write(my_print(trie))
