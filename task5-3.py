def rectangle_area(a, b):
    return a * b

def circle_area(r):
    pi = 3.1415926535
    return pi * r * r

def triangle_area(a, h):
    return 0.5 * a * h


print("Какая фигура?")
print("1 — прямоугольник")
print("2 — круг")
print("3 — треугольник")
figure = input("Введите номер: ")

if figure == "1":
    a = float(input("Введите длину: "))
    b = float(input("Введите ширину: "))
    area = rectangle_area(a, b)
    print(f"Площадь прямоугольника: {area}")

elif figure == "2":
    r = float(input("Введите радиус: "))
    area = circle_area(r)
    print(f"Площадь круга: {area}")

elif figure == "3":
    a = float(input("Введите основание: "))
    h = float(input("Введите высоту: "))
    area = triangle_area(a, h)
    print(f"Площадь треугольника: {area}")

else:
    print("Неверный выбор фигуры")
