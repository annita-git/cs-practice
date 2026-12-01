def add(a, b):
    return a + b


def sub(a, b):
    return a - b


def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        return "Ошибка: деление на ноль"
    return a / b

a = float(input("Первое число: "))
b = float(input("Второе число: "))
print("Сумма:", add(a, b))
print("Разность:", sub(a, b))
print("Произведение:", mul(a, b))
print("Деление: ", div(a, b))
