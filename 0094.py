from fractions import Fraction


def cong(a, b):
    return a + b


def tru(a, b):
    return a - b


def nhan(a, b):
    return a * b


def chia(a, b):
    return a / b


x1, y1, x2, y2 = map(int, input().split())
a = Fraction(x1, y1)
b = Fraction(x2, y2)
operat = input()

if operat == "+":
    print(cong(a, b))
elif operat == "-":
    print(tru(a, b))
elif operat == "*":
    print(nhan(a, b))
elif operat == "/":
    print(chia(a, b))
