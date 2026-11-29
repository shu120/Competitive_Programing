N, M = map(int, input().split())
A = list(map(int, input().split()))

P = set(A)

for _ in range(M):
    X, Y = map(int, input().split())
    P.remove(X)
    P.add(Y)

ans = sorted(P)

print(*ans)
