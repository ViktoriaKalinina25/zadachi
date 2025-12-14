osadki = {
    "Январь": 42,
    "Февраль": 35,
    "Март": 28,
    "Апрель": 55,
    "Май": 61,
    "Июнь": 74,
    "Июль": 80,
    "Август": 70,
    "Сентябрь": 58,
    "Октябрь": 50,
    "Ноябрь": 47,
    "Декабрь": 40
}

sorted_months = dict(sorted(osadki.items(), key=lambda item: item[1]))

print("Месяцы, отсортированные по возрастанию осадков:")
for month, amount in sorted_months.items():
    print(month, "-", amount)
