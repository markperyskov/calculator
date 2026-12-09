# сложение
def add(x,y):
    return x + y

# вычитание
def subtract(x,y):
    return x - y

# умножение
def multiply(x,y):
    return x * y

# деление
def divide(x,y):
    if y == 0:
        return "Ошибка: на ноль делить нельзя!"
    return x / y

print("Выберите операцию:")
print("1. Сложение")
print("2. Вычитание")
print("3. Умножение")
print("4. Деление")

# бесконечный цикл работы, пока не выключат
while True:
    # Получаем выбор пользователя
    choice = input("\nВведите номер операции (1/2/3/4):")

# Проверка ввода
    if choice in ('1', '2', '3', '4'):
        try:
            num1 = float(input("Введите первое число: "))
            num2 = float(input("Введите второе число: "))
        except ValueError:
            print("Ошибка! Введите число а не текст. ")
            continue

        if choice == '1':
            print(f"{num1} + {num2} = {add(num1, num2)}")
        elif choice == '2':
            print(f"{num1} - {num2} = {subtract(num1, num2)}")
        elif choice == '3':
            print(f"{num1} * {num2} = {multiply(num1, num2)}")
        elif choice == '4':
            print(f"{num1} / {num2} = {divide(num1, num2)}")

    # Спрашиваем хочет ли продолжить
        next_calculation = input("\nХотите ли продолжить? (да/нет): ")
        if next_calculation.lower() !='да':
            print("Калькулятор выключен. Пока!")
            break
    else:
        print("Неверный ввод. Пожалуйста, выберите 1, 2, 3 или 4. ")    
