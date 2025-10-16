import random
b = random.randint(0, 11)
count = 0

while count < 3:
    a = input("Введите число от 1 до 10.\n")
    a = float(a)

    if a < 1 or a > 10:
        print("Число должно быть в диапазоне от 1 до 10.")
        continue
    if a > b:
        print("Введенное число больше загаданного.")
    elif a < b:
        print("Введенное число меньше загаданного.")
    else:
        print("Вы угадали число!")
        break
    count += 1

if count == 3:
    print(f"К сожалению, вы проиграли. Загаданное число было: {b}.")
