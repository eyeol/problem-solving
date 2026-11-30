import sys

data = sys.stdin.read().split()

# 도시 개수, 출발 도시, 도착 도시, 교통 수단 개수
N, s, e, M = map(int, data[:4])
money = list(map(int, data[4 + 3 * M:]))
N_INF = float("-inf")

adj = [[] for _ in range(N)]
for i in range(4, 4 + 3 * M, 3):
    u, v, w = int(data[i]), int(data[i + 1]), int(data[i + 2])
    adj[u].append((v, money[v] - w))

profit = [N_INF] * N  # 이윤
profit[s] = money[s]

# V-1 반복
for _ in range(N - 1):
    updated = False
    # 모든 간선에 대해 relax
    for u in range(N):  
        for v, gain in adj[u]:  # u to v
            alt = profit[u] + gain
            if alt > profit[v]:  # 기존 이윤보다 크면 갱신
                profit[v] = alt
                updated = True
    # 갱신이 없으면 조기 종료
    if not updated:
        break

visited = [False] * N
stack = []
for u in range(N):
    for v, gain in adj[u]:
        if profit[v] < profit[u] + gain and not visited[v]:
            visited[v] = True
            stack.append(v)

while stack:
    u = stack.pop()
    for v, _ in adj[u]:
        if not visited[v]:
            visited[v] = True
            stack.append(v)

if profit[e] == N_INF:  # 도착 불가
    print("gg")
elif visited[e]: 
    print("Gee")
else:
    print(profit[e])