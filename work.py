binary = input("Enter a binary number: ")

decimal = 0
power = len(binary) - 1

for digit in binary:
    if digit not in '01':
        print("Invalid binary number")
        break
    decimal += int(digit) * (2 ** power)
    power -= 1
else:
    print("Decimal value:", decimal)

