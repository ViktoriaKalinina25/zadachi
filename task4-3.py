height = int(input("Введите высоту елки: "))
symbol = input("Введите символ: ")

width = height * 2

top = ' ' * (width // 2) + '||'
print(top)

for i in range(1, height - 1):
    left = symbol * i 
    right = symbol * i
    spaces = ' ' * (height - i)
    line = spaces + left + '||' + right + spaces
    print(line)

print(top)