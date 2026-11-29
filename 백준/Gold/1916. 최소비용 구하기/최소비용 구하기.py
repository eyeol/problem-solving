import heapq
import sys

input = sys.stdin.readline

N = int(input())  # 1 to 100000
M = int(input())  # 1 to 1000

INF = float("inf")

# padding
adj = [[] for _ in range(N + 1)]

# u, v, w
for _ in range(M):
    u, v, w = map(int, input().split())
    adj[u].append((v, w))

s, e = map(int, input().split())

dist = [INF] * (N + 1)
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
            heapq.heappush(q, (alt, v))

print(dist[e])
