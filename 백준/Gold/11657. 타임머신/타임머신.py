import heapq
import sys

input = sys.stdin.readline

N, M = map(int, input().split())
INF = float("inf")

adj = [[] for _ in range(N + 1)]

# u, v, w
for _ in range(M):
    u, v, w = map(int, input().split())
    adj[u].append((v, w))

## init
dist = [INF] * (N + 1)

s = 1
dist[s] = 0

## V-1 loop
for _ in range(N - 1):
    # 모든 간선
    for u in range(1, N + 1):  # 1 to N
        for v, w in adj[u]:
            # relax
            alt = dist[u] + w
            if alt < dist[v]:
                dist[v] = alt

# negative cycle 검사
neg_cycle = False
for u in range(1, N + 1):  # 1 to N
    for v, w in adj[u]:
        if dist[v] > dist[u] + w:
            neg_cycle = True

if neg_cycle:
    print(-1)
else:
    if N == 1:
        print(0)
    else:
        for i in range(2, N + 1):  # 2 to N
            if dist[i] == INF:
                print(-1)
            else:
                print(dist[i])
