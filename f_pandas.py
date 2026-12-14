import pandas as pd


def pandas_table(data):
    """pandas: будує таблицю і сортує її за віком."""
    df = pd.DataFrame(data)
    return df.sort_values("age")
