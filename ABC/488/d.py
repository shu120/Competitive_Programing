N = int(input())
P = list(map(int, input().split()))
P = [x - 1 for x in P]

curr = list(range(N))
jump = P

k = N

while k:
    if k % 2 == 1:
        for i in range(N):
            curr[i] = jump[curr[i]]

    nxt = [0] * N

    for i in range(N):
        nxt[i] = jump[jump[i]]

    jump = nxt
    k //= 2

cnt = [0] * N

for x in curr:
    cnt[x] += 1

ans = 0

for x in cnt:
    ans += x * (x - 1) // 2

print(ans)
