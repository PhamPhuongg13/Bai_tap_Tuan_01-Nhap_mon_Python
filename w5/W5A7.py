def calculator(num1, num2, operat):
    if operat == "+":
        return round(num1 + num2, 2)
    if operat == "-":
        return round(num1 - num2, 2)
    if operat == "*":
        return round(num1 * num2, 2)
    if operat == "/":
        return round(num1 / num2, 2)
    return None


assert calculator(5, 2, "+") == 7
assert calculator(5, 2, "/") == 2.5
assert calculator(3, 2, "^") is None

num1, num2 = map(float, input().split())
operat = input()
print(calculator(num1, num2, operat))
