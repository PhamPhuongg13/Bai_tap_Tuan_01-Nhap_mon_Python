def find_value(a, k):
    for i in range(len(a)):
        if a[i] == k:
            return i
    return -1


assert find_value([1, 3, 5, 3], 3) == 1
assert find_value([1, 2, 4], 3) == -1

n = int(input())
a = list(map(int, input().split()))
k = int(input())
print(find_value(a, k))
