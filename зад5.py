# функция для проверки сложности пароля
def is_password_valid(password):
    # проверка длины пароля
    if len(password) < 5:
        return False, "Длина пароля должна быть не менее 5 символов."

    has_upper = False
    has_lower = False
    has_num = False

    # проверка наличия заглавных букв, строчных букв и цифр
    for char in password:
        if char.isupper():
            has_upper = True
        elif char.islower():
            has_lower = True
        elif char.isdigit():
            has_num = True
        elif char in '@#%':
            return False, "Пароль не должен содержать символы @, #, %."

    # проверка на наличие хотя бы одной заглавной буквы, одной строчной и одной цифры
    if not (has_upper and has_lower and has_num):
        return False, "Пароль должен содержать хотя бы одну заглавную и одну строчную буквы, а также хотя бы одну цифру."

    return True, "Пароль принят."

# основной цикл ввода пароля
while True:
    user_password = input("Введите пароль: ")
    is_valid, message = is_password_valid(user_password)

    if is_valid:
        print(message)
        break  # выход из цикла, если пароль действительный
    else:
        print(message)
