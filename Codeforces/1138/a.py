import math


def lcm(a, b):
    return a // math.gcd(a, b) * b


T = int(input())

for _ in range(T):
    L, A, B = map(int, input().split())

    a = math.gcd(L, A)
    b = math.gcd(L, B)

    print(L // lcm(a, b))
