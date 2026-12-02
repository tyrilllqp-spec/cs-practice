import numpy as np


def main():
    hours = np.arange(0, 22, 3)
    line = np.linspace(0, 1, 5)
    zeros = np.zeros(6, dtype=int)
    unknown_table = np.full((2, 3), -1)
    identity = np.eye(3, dtype=int)

    print("1. Создание массивов")
    print("hours:", hours)
    print("shape, ndim, size, dtype:", hours.shape, hours.ndim, hours.size, hours.dtype)
    print("line:", line)
    print("zeros:", zeros)
    print("unknown_table:\n", unknown_table)
    print("identity:\n", identity)

    print("\n2. Срезы вектора")
    print("Третий элемент:", hours[2])
    print("Последний элемент:", hours[-1])
    print("Индексы 2–5:", hours[2:6])
    print("Каждый второй:", hours[::2])
    print("В обратном порядке:", hours[::-1])

    print("\n3. Строки и столбцы")
    temperatures = np.array([
        [12, 14, 13, 15],
        [11, 13, 16, 17],
        [10, 12, 15, 18],
    ])
    print("shape, ndim, size:", temperatures.shape, temperatures.ndim, temperatures.size)
    print("Вторая строка, третий столбец:", temperatures[1, 2])
    print("Первая строка:", temperatures[0])
    print("Последний столбец:", temperatures[:, -1])
    print("Первые две строки без первого столбца:\n", temperatures[:2, 1:])
    center = temperatures[:2, 1:3]
    print("Центральный фрагмент:\n", center)
    print("Форма:", center.shape)

    print("\n4. Прямоугольные срезы")
    matrix = np.arange(1, 26).reshape(5, 5)
    print_slice("Первые три строки", matrix[:3])
    print_slice("Последние две строки", matrix[-2:])
    print_slice("Первые два столбца", matrix[:, :2])
    print_slice("Строки 1–3, столбцы 2–4", matrix[1:4, 2:5])
    print_slice("Правый нижний угол", matrix[-2:, -2:])

    print("\n5. Изменение срезами")
    # Копия хранит свои данные, поэтому присваивания не меняют исходный массив.
    changed_hours = hours.copy()
    changed_hours[2:5] = 99
    changed_hours[::2] = -1
    print("Итоговый вектор:", changed_hours)
    print("Исходный вектор:", hours)

    changed_matrix = matrix.copy()
    changed_matrix[1, :] = 0
    changed_matrix[:, -1] = -1
    changed_matrix[1:4, 1:4] = 100
    print("Итоговая матрица:\n", changed_matrix)
    print("Исходная матрица:\n", matrix)

    print("\n6. Изменение формы")
    numbers = np.arange(12)
    # 3 * 4 = 12: все числа помещаются. Для формы (5, 3) понадобилось бы 15 чисел.
    table = numbers.reshape(3, 4)
    transposed = table.T
    print("numbers:", numbers.shape)
    print("table:", table.shape)
    print("transposed:", transposed.shape)


def print_slice(label, fragment):
    print(f"{label}:\n", fragment)
    print("Форма:", fragment.shape)


if __name__ == "__main__":
    main()
