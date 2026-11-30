import sys
from collections import deque

input = sys.stdin.readline

# 도시 개수, 출발 도시, 도착 도시, 교통 수단 개수
N, s, e, M = map(int, input().split())
N_INF = float("-inf")

adj = [[] for _ in range(N)]

for _ in range(M):
    u, v, w = map(int, input().split())
    adj[u].append((v, w))

money = list(map(int, input().split()))

profit = [N_INF] * N  # 이윤
profit[s] = money[s]

# 간선 (u, v)를 타면 이윤이 money[v] - w만큼 변한다
# 이 값의 부호가 섞여 있어서 벨만-포드

# V-1 반복
for _ in range(N - 1):
    # 모든 간선에 대해 relax
    for u in range(N):  # 도시 번호는 0 to N-1
        for v, w in adj[u]:  # u to v
            alt = profit[u] - w + money[v]
            if alt > profit[v]:  # 기존 이윤보다 크면 갱신
                profit[v] = alt

# 아직도 커지는 정점 = 양수 사이클의 영향을 받는 정점
cycle_nodes = []

for u in range(N):
    for v, w in adj[u]:
        # 더 커지는 경로가 있다면
        if profit[v] < profit[u] - w + money[v]:
            cycle_nodes.append(v)


# starts 중 하나에서라도 e에 도달 가능한지 체크
def reachable(starts):
    q = deque(starts)
    visited = [False] * N
    for v in starts:
        visited[v] = True

    while q:
        out = q.popleft()
        if out == e:
            return True
        for v, _ in adj[out]:
            if not visited[v]:
                q.append(v)
                visited[v] = True

    return False


if profit[e] == N_INF:  # 도착 불가
    print("gg")
elif reachable(cycle_nodes):  # 사이클에서 e로 갈 수 있음
    print("Gee")
else:
    print(profit[e])