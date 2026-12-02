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


if __name__ == "__main__":
    main()
