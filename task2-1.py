# <
# >
# <=
# >=
# ==
# !=

# and логическое и
# or Логичесткое или
# not логическое отрицание

# and 
# True and False = False
# False and True = False
# False and False = False
# True and True = True

# or 
# True or False = True
# False or True = True
# True or True = True
# False or False = False

# not 
# True = False
# False = True

month_number = int(input("Введите номер месяца: "))

# 3, 4, 5 - Весна
# 6, 7, 8 - Лето
# 9, 10, 11 - Осень

# Если месяц больше или равняется 3 и месяц меньше или равняется 5 то время года весна
if (month_number >= 3) and (month_number <= 5):
    print("Весна")
elif (month_number >= 6) and (month_number <= 8):
    print("Лето")
elif (month_number >= 9) and (month_number <= 11):
    print("Осень")
else:
    print("Зима")

# 4
# if True and True:
#     print("Весна")
# elif False and True:
#     print("Лето")
# elif False and True:
#     print("Осень")
# else:
#     print("Зима")