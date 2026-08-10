

        parent = list(range(n + 1))
        rank = [0] * (n + 1)

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            pu = find(x)
            pv = find(y)

            if pu == pv:
                return

            if rank[pu] < rank[pv]:
                parent[pu] = pv

            elif rank[pu] > rank[pv]:
                parent[pv] = pu

            else:
                parent[pu]=pv
                rank[pv] += 1

