import random

random_number = random.randint(1, 10)

is_vin = False

for _ in range(3):
    user_number = int(input("Введите число: "))
    if user_number > random_number:
        print("Ваше число больше")
    elif user_number < random_number:
        print("Ваше число меньше")
    else:
        print("Вы угадали")
        is_vin = True
        break

if not is_vin:
    print("Вы не угадали :(")
    print(f"Загаданное число: {random_number}")