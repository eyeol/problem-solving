import heapq
import sys

input = sys.stdin.readline

V, E = map(int, input().split())
INF = 1000_000_000

s = int(input())

# 0행과 0열은 안씀; padding
adj = [[] for _ in range(V + 1)]

# u, v, w
for _ in range(E):
    u, v, w = map(int, input().split())
    adj[u].append((v, w))

dist = [INF for _ in range(V + 1)]
dist[s] = 0

q = [(0, s)]

while q:
    # extract-min
    cur_dist, u = heapq.heappop(q)
    if cur_dist > dist[u]:
        continue

    # relax
    for v, w in adj[u]:
        alt = cur_dist + w
        if alt < dist[v]:
            dist[v] = alt
            heapq.heappush(q, (dist[v], v))

for i in range(1, V + 1):
    if dist[i] == INF:
        print("INF")
    else:
        print(dist[i])
