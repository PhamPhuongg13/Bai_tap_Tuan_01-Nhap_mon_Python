def factorial(n):
    gt = 1
    for i in range(1, n + 1):
        gt *= i
    return gt


assert factorial(0) == 1
assert factorial(5) == 120

n = int(input())
print(factorial(n))
