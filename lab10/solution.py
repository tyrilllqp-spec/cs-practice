import numpy as np


def make_table(rows: int, columns: int) -> list[list[int]]:
    return np.arange(rows * columns).reshape(rows, columns).tolist()


def rectangle(
    matrix: list[list[float]],
    row_start: int,
    row_stop: int,
    column_start: int,
    column_stop: int,
) -> list[list[float]]:
    table = np.asarray(matrix, dtype=float)
    return table[row_start:row_stop, column_start:column_stop].tolist()


def replace_rectangle(
    matrix: list[list[float]],
    row_start: int,
    row_stop: int,
    column_start: int,
    column_stop: int,
    value: float,
) -> list[list[float]]:
    table = np.asarray(matrix, dtype=float).copy()
    table[row_start:row_stop, column_start:column_stop] = value
    return table.tolist()


def matrix_vector_product(matrix: list[list[float]], vector: list[float]) -> list[float]:
    table = np.asarray(matrix, dtype=float)
    values = np.asarray(vector, dtype=float)
    return (table @ values).tolist()
