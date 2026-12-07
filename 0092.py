def ham_ngoai(n):
    def ham_trong():
        return n * n

    return ham_trong()


n = int(input())
print(ham_ngoai(n))
