import sys
input = sys.stdin.readline

T = int(input())

for _ in range(T):
    N, M = map(int, input().split())

    edge = []

    for _ in range(M):
        u, v, c = map(int, input().split())
        u -= 1
        v -= 1
        edge.append((c, u, v))

    edge.sort()

    best = [0] * N
    ans = 0
    left = 0

    while left < M:
        right = left
        weight = edge[left][0]
        update = []

        while right < M and edge[right][0] == weight:
            c, u, v = edge[right]

            update.append((u, best[v] + c))
            update.append((v, best[u] + c))

            right += 1

        for v, val in update:
            best[v] = max(best[v], val)
            ans = max(ans, best[v])

        left = right

    print(ans)
