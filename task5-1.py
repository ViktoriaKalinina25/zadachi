total_result = 0
n = int(input("Введите N: "))

def factorial(i):
    result = 1
    for i in range(1, i + 1):
        result *= i
    return result

for i in range(n):
    total_result += factorial(i)
print(total_result)