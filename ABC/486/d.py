N = int(input())
INF = 10 ** 18

mnst = []

for _ in range(N):
    L, P = map(int, input().split())
    mnst.append((L, P))

cnt = mnst[-1][0] - 1

if cnt > N - 1:
    print(-1)
    exit()

dp = [INF] * (cnt + 1)
dp[0] = 0

for i in range(N - 1):
    L, P = mnst[i]

    for k in range(cnt - 1, -1, -1):
        if dp[k] == INF:
            continue

        if k + 1 >= L:
            dp[k + 1] = min(dp[k + 1], dp[k] + P)

if dp[cnt] == INF:
    print(-1)

else:
    print(dp[cnt] + mnst[-1][1])
