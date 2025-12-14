total_result = 0
n = int(input("Введите N: "))

for i in range(n):
    result = 1
    for i in range(1, i + 1):
        result *= i
    total_result += result
print(total_result)