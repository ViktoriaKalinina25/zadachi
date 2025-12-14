sumbol_number = int(input("Введите номер символа: "))

if ((sumbol_number >= 101) and (sumbol_number <= 132)) or ((sumbol_number >= 141) and (sumbol_number <= 172)):
    print("Английская буква")
else:
    print("Иной символ")