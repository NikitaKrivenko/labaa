import time

from tqdm import tqdm


def tqdm_progress(steps=20):
    """tqdm: показує прогрес-бар."""
    for _ in tqdm(range(steps), desc="Обробка"):
        time.sleep(0.05)
