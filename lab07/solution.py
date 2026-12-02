import numpy as np


def reshape_rows(values: list[float], width: int) -> list[list[float]]:
    if width <= 0 or len(values) % width:
        return []
    data = np.asarray(values, dtype=float)
    return data.reshape(len(values) // width, width).round(6).tolist()


def block(
    matrix: list[list[float]], rows: list[int], columns: list[int]
) -> list[list[float]]:
    if not matrix or not rows:
        return []
    table = np.asarray(matrix, dtype=float)
    # np.ix_ выбирает каждую указанную строку со всеми указанными столбцами.
    return table[np.ix_(rows, columns)].round(6).tolist()


def column_means(matrix: list[list[float]]) -> list[float]:
    if not matrix:
        return []
    table = np.asarray(matrix, dtype=float)
    return table.mean(axis=0).round(6).tolist()


def column_range(matrix: list[list[float]], column: int) -> float:
    if not matrix or not matrix[0]:
        return 0.0
    values = np.asarray(matrix, dtype=float)[:, column]
    return round(float(values.max() - values.min()), 6)
