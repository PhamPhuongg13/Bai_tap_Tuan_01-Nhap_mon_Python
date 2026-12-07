def min_of_three(a, b, c):
    nho_nhat = a
    if b < nho_nhat:
        nho_nhat = b
    if c < nho_nhat:
        nho_nhat = c
    return nho_nhat


a, b, c = map(int, input().split())
print(min_of_three(a, b, c))
