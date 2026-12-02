import numpy as np


def make_hours() -> list[int]:
    return np.arange(0, 22, 3).tolist()


def vector_report(values: list[float]) -> dict:
    data = np.asarray(values, dtype=float)
    return {
        "third": float(data[2]),
        "last": float(data[-1]),
        "middle": data[2:6].tolist(),
        "every_second": data[::2].tolist(),
        "reversed": data[::-1].tolist(),
    }
