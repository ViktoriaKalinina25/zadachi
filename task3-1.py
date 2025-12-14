# names = ["ваня", "даня", "саня"]
# for name in names:
#     print(name) 


# for name in ["ваня", "даня", "саня"]:
#     print(name) 


# for i in range(10): # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
#     print(i)


# for i in range(5, 12): # [5, 6, 7, 8, 9, 10, 11]
#     print(i)

# for i in range(5, 12, 2): # [5, 7, 9, 11]
#     print(i)


# for i in range(20):
#     if i == 11:
#         break
#     else:
#         print(i)

# for i in range(20):
#     if i == 11:
#         continue
#     else:
#         print(i)


# Формула для составлениия цикла while
# while условие:
#     действия при выполнении условия

# user_number = int(input("Введи число или 0 для останоки"))
# score = 0

# while user_number != 0:
#     score += user_number
#     user_number = int(input("Введи число или 0 для останоки"))

# print(score)



# score = 1
# while True:
#     print(score)
#     score *= 234567

user_number = int(input("Введи число или -1 для останоки"))
score = 0
while user_number != -1:
    score += user_number
    user_number = int(input("Введи число или -1 для останоки"))

print(score)