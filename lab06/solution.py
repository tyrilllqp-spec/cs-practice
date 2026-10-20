# Четыре маленькие функции над словарями и множествами.
def count_items(values: list) -> dict:
    counts = {}
    for value in values:
        counts[value] = counts.get(value, 0) + 1
    return counts


def unique_sorted(values: list) -> list:
    return sorted(set(values))


def common(first: list, second: list) -> list:
    return sorted(set(first) & set(second))


def only_in_first(first: list, second: list) -> list:
    return sorted(set(first) - set(second))


# >>> count_items(['ошибка', 'запуск', 'ошибка', 'проверка'])
# {'ошибка': 2, 'запуск': 1, 'проверка': 1}
# >>> unique_sorted(['ошибка', 'запуск', 'ошибка', 'проверка'])
# ['запуск', 'ошибка', 'проверка']

# >>> common(['иванов', 'петрова'], ['петрова', 'котов'])
# ['петрова']
# >>> only_in_first(['иванов', 'петрова'], ['петрова', 'котов'])
# ['иванов']

# >>> count_items([3, 1, 2, 1])
# {3: 1, 1: 2, 2: 1}
# >>> unique_sorted([3, 1, 2, 1])
# [1, 2, 3]

# >>> common([3, 1, 1, 2], [2, 3, 3])
# [2, 3]
# >>> only_in_first([3, 1, 1, 2], [2, 3, 3])
# [1]

# >>> count_items([])
# {}
# >>> unique_sorted([])
# []
# >>> common([], [1, 2])
# []
# >>> only_in_first([], [1, 2])
# []

# >>> common([-2, 0, 4, -2], [-2, 5])
# [-2]
# >>> only_in_first([-2, 0, 4, -2], [-2, 5])
# [0, 4]
