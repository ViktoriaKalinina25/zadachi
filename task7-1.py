filename = "group_1.txt"

f = open(filename, "w", encoding="utf-8")

while True:
    surname = input("Введите фамилию студента: ")
    email = input("Введите почтовый адрес: ")

    f.write(surname + " - " + email + "\n")

    choice = input("Ввести еще данные? (да/нет): ")
    if choice.lower() != "да":
        break

f.close()
print("\nСписок студентов из файла:")

f = open(filename, "r", encoding="utf-8")
for line in f:
    print(line.strip())
f.close()
