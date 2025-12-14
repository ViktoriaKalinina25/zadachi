def decimal_to_binary(n: int) -> str:
    if n == 0:
        return "0"
    
    binary = ""
    while n > 0:
        binary = str(n % 2) + binary
        n //= 2
    return binary


decimal_number = int(input("Введите десятичное число: "))
binary_number = decimal_to_binary(decimal_number)

print(f"Десятичное число: {decimal_number}")
print(f"Двоичное представление: {binary_number}")
