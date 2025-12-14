number = input("Введите натуральное число: ")

max_number = int(number[0])

for i in number:
    if int(i) > max_number:
        max_number = int(i)

print(max_number)