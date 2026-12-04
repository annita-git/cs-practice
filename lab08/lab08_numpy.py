import numpy as np


# ==========================================
# Задание 1. Создание векторов и матриц
# ==========================================
print("--- Задание 1 ---")
hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.eye(3)

print("hours:", hours)
print("shape:", hours.shape)
print("ndim:", hours.ndim)
print("size:", hours.size)
print("dtype:", hours.dtype)
print("line:", line)
print("zeros:", zeros)
print("unknown_table:\n", unknown_table)
print("identity:\n", identity)


# ==========================================
# Задание 2. Индексы и срезы в векторе
# ==========================================
print("\n--- Задание 2 ---")
print("Третий элемент:", hours[2])
print("Последний элемент:", hours[-1])
print("Элементы с индексами 2–5:", hours[2:6])
print("Каждый второй элемент:", hours[::2])
print("В обратном порядке:", hours[::-1])


# ==========================================
# Задание 3. Строки и столбцы таблицы
# ==========================================
print("\n--- Задание 3 ---")
temperatures = np.array([[12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18]
])

print("Форма:", temperatures.shape)
print("Число измерений:", temperatures.ndim)
print("Число элементов:", temperatures.size)
print("Вторая строка, третий столбец:", temperatures[1, 2])
print("Первая строка:", temperatures[0])
print("Последний столбец:", temperatures[:, -1])
print("Первые две строки без первого столбца:\n", temperatures[:2, 1:])

center = temperatures[0:2, 1:3]
print("Центральный фрагмент 2x2:\n", center)
print("Форма центрального фрагмента:", center.shape)

# Задание 4. Прямоугольные срезы
# ==========================================
print("\n--- Задание 4 ---")
matrix = np.arange(1, 26).reshape(5, 5)

part1 = matrix[:3]
print("Первые три строки:\n", part1, "\nshape:", part1.shape)

part2 = matrix[-2:]
print("Последние две строки:\n", part2, "\nshape:", part2.shape)

part3 = matrix[:, :2]
print("Первые два столбца:\n", part3, "\nshape:", part3.shape)

part4 = matrix[1:4, 2:5]
print("Строки 1–3 и столбцы 2–4:\n", part4, "\nshape:", part4.shape)

part5 = matrix[-2:, -2:]
print("Угловой блок 2x2 в правом нижнем углу:\n", part5, "\nshape:", part5.shape)


# ==========================================
# Задание 5. Изменение массива с помощью срезов
# ==========================================
print("\n--- Задание 5 ---")
# Запуск примеров из условия
vector = np.array([10, 20, 30, 40, 50])
vector[1:4] = 0

small_matrix = np.arange(1, 10).reshape(3, 3)
small_matrix[0, :] = -1
small_matrix[1:, 1:] = 9

# Работа с hours
# Метод .copy() нужен для создания независимой копии данных в памяти.
# Без него присваивание (changed_hours = hours) создаст лишь ссылку (представление)
# на тот же самый массив, и любые изменения в changed_hours испортят исходный hours.
changed_hours = hours.copy()
changed_hours[2:5] = 99
changed_hours[1::2] = -1

print("changed_hours:", changed_hours)
print("Исходный hours:", hours)

# Работа с matrix
changed_matrix = matrix.copy()
changed_matrix[1, :] = 0          # вторая строка (индекс 1) -> нули
changed_matrix[:, -1] = -1        # последний столбец -> -1
changed_matrix[1:4, 1:4] = 100    # центральный блок 3x3 (индексы 1–3) -> 100

print("changed_matrix:\n", changed_matrix)
print("Исходный matrix:\n", matrix)


# ==========================================
# Задание 6. Изменение формы
# ==========================================
print("\n--- Задание 6 ---")
numbers = np.arange(12)
table = numbers.reshape(3, 4)
transposed = table.T

print("Форма numbers:", numbers.shape)
print("Форма table:", table.shape)
print("Форма transposed:", transposed.shape)

# Объяснение:
# reshape(3, 4) работает, потому что произведение новых размеров (3 * 4 = 12)
# точно совпадает с общим количеством элементов в исходном массиве numbers (12).
# reshape(5, 3) вызовет ошибку ValueError, так как для такой таблицы требуется
# 5 * 3 = 15 элементов, а в массиве их только 12 (не хватает данных для заполнения).

