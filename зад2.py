import random

# инициализация количества яблок
apples = random.randint(10, 20)
print(f"Всего яблок: {apples}")

# основной игровой цикл
while apples > 0:
    if apples <= 3:  # проверка на ближайшую победу
        print("Осталось яблок 1-3, компьютер готовится победить!")

    # ход игрока
    while True:
        try:
            value = int(input("Введите количество яблок, которое хотите взять (от 1 до 3): \n"))
            if 1 <= value <= 3:
                break  # корректный ввод, выходим из цикла
            else:
                print("Введите корректное число (от 1 до 3).\n")
        except ValueError:
            print("Пожалуйста, введите числовое значение.\n")

    apples -= value

    if apples <= 0:
        print("Вы победили!")
        break

    # ход компьютера
    computer_move = random.randint(1, 3)
    apples -= computer_move
    print(f"Компьютер взял {computer_move} яблок(-а).")
    
    if apples <= 0:
        print("Компьютер победил!")
        break

    print(f"Осталось яблок: {apples}")
