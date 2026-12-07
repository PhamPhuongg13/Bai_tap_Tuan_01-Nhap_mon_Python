def ucln(a, b):
    a = abs(a)
    b = abs(b)

    while b != 0:
        a, b = b, a % b

    return a


a, b = map(int, input().split())
print(ucln(a, b))
