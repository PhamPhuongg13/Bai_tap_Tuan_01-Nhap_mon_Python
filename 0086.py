import math


def dien_tich(a, b, c):
    p = (a + b + c) / 2
    return math.sqrt(p * (p - a) * (p - b) * (p - c))


a, b, c = map(float, input().split())
print(dien_tich(a, b, c))
