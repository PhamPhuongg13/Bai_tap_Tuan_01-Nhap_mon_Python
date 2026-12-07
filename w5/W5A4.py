def is_perfect(n):
    if n <= 1:
        return False

    tong = 1

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            tong += i
            if i != n // i:
                tong += n // i

    return tong == n


n = int(input())

if is_perfect(n):
    print("true")
else:
    print("false")
