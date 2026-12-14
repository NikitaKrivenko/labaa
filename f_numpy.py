import numpy as np


def numpy_stats(count=10):
    """numpy: створює масив випадкових чисел і рахує середнє."""
    arr = np.random.randint(1, 100, size=count)
    return arr.tolist(), float(np.mean(arr))
