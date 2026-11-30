import sys
from collections import deque

input = sys.stdin.readline

# 도시 개수, 출발 도시, 도착 도시, 교통 수단 개수
N, s, e, M = map(int, input().split())
N_INF = float("-inf")

adj = [[] for _ in range(N + 1)]

for _ in range(M):
    u, v, w = map(int, input().split())
    adj[u].append((v, w))

money = list(map(int, input().split()))

profit = [N_INF] * N  # 이윤
profit[s] = money[s]

# 이걸 보고 어떻게 벨만-포드를 떠올릴지 감이 잘 안잡힘

# V-1 반복
for _ in range(N - 1):
    # 모든 간선에 대해 relax
    for u in range(N):  # 도시 번호는 0 to N-1
        for v, w in adj[u]:  # u to v
            alt = profit[u] - w + money[v]
            if alt > profit[v]:  # 기존 이윤보다 크면 갱신
                profit[v] = alt

# positive_cycle 있는지 검사
has_pos = []

for u in range(N):
    for v, w in adj[u]:
        # 더 커지는 경로가 있다면
        if profit[v] < profit[u] - w + money[v]:
            has_pos.append(v)


# 도달 가능한지 체크
def reachable(u):
    q = deque([u])
    visited = [0] * N
    visited[u] = 1
    while q:
        out = q.popleft()
        if out == e:
            return True
        for v, _ in adj[out]:
            if not visited[v]:
                q.append(v)
                visited[v] = 1

    return False


# 도착 불가
if profit[e] == N_INF:
    print("gg")
else:  # 도착 가능
    # Gee인지 아닌지 체크
    is_Gee = False
    for v in has_pos:
        if reachable(v):
            print("Gee")
            is_Gee = True
            break

    if not is_Gee:
        print(profit[e])
