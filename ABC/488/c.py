N = int(input())
S = input()

ONE = S.count("1")

cnt = 0
for i in range(ONE):
    if S[i] == "1":
        cnt += 1

max_cnt = cnt

for i in range(ONE, N):
    if S[i] == "1":
        cnt += 1
    if S[i - ONE] == "1":
        cnt -= 1

    max_cnt = max(max_cnt, cnt)

print(ONE - max_cnt)
