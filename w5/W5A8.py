def hamming(a, b):
    if len(a) != len(b):
        return -1

    count = 0
    for i in range(len(a)):
        if a[i] != b[i]:
            count += 1
    return count


assert hamming("10101", "10011") == 2
assert hamming("abc", "abc") == 0
assert hamming("ab", "abc") == -1

a = input()
b = input()
print(hamming(a, b))
