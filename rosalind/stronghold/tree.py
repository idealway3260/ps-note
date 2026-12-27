def dfs(curr, visited):
    for next in G[curr]:
        if not visited[next]:
            visited[next] = True
            dfs(next, visited)

with open("rosalind_tree.txt", "r") as fin:
    n = int(fin.readline().strip())
    G = [[] for i in range(n+1)]
    while True:
        buf = fin.readline()
        if not buf:
            break
        u, v = map(int, buf.strip().split())
        G[u].append(v)
        G[v].append(u)
visited = [False for i in range(n+1)]
ans = 0
for i in range(1, n+1):
    if not visited[i]:
        visited[i] = True
        dfs(i, visited)
        ans += 1
with open("rosalind_tree_out.txt", "w") as fout:
    fout.write(str(ans-1))
