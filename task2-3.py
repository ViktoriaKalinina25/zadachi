# градусы * 1.8 + 32
# фарингейты - 32 / 1.8

temperatur_type = input("Введи тип шкалы(градусы или фаренгейты): ")
temperatur = float(input("Введи значение температуры: "))

if temperatur_type == "градусы":
    print(temperatur * 1.8 + 32)
else:
    print((temperatur - 32) / 1.8)